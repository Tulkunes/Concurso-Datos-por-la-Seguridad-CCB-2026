"""
percepcion_victimizacion.py — IRET e IBPV por localidad usando EPV 2024 con FEX.
DataJam 2026 — Reto 1: Seguridad Empresarial

IRET = Índice de Riesgo Empresarial por Territorio (por localidad)
IBPV = Índice de Brecha Percepción-Victimización (por ciudad, ECSC)

Genera:
  outputs/figures/percepcion/ibpv_ciudades.png
  outputs/figures/percepcion/iret_localidades.png
  outputs/figures/percepcion/percep_vs_victimizacion.png
  outputs/data_exports/iret_por_localidad_2024.csv
  outputs/data_exports/ibpv_ecsc_2024.csv
"""

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

ROOT = Path(__file__).parent.parent.parent
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd

from src.data.loader import load_epv_2024, extraer_ciudad_ecsc
from src.utils.stats import prop_ponderada_val, pearson_ic
from src.viz.plots import barras_ciudades, dispersion_correlacion

FIGURES_PERCEP = ROOT / "outputs" / "figures" / "percepcion"
FIGURES_PERCEP.mkdir(parents=True, exist_ok=True)
EXPORTS = ROOT / "outputs" / "data_exports"
EXPORTS.mkdir(parents=True, exist_ok=True)

FEX = "FACTOR"
LOC = "LOCALIDAD"

LOCALIDAD_NOMBRE = {
    1: "Usaquén", 2: "Chapinero", 3: "Santa Fe", 4: "San Cristóbal",
    5: "Usme", 6: "Tunjuelito", 7: "Bosa", 8: "Kennedy", 9: "Fontibón",
    10: "Engativá", 11: "Suba", 12: "Barrios Unidos", 13: "Teusaquillo",
    14: "Los Mártires", 15: "Antonio Nariño", 16: "Puente Aranda",
    17: "La Candelaria", 18: "Rafael Uribe Uribe", 19: "Ciudad Bolívar",
}

# ============================================================================
# 1. IBPV por ciudad (ECSC 2024-publicación / datos 2023)
# ============================================================================
print("=" * 60)
print("1. IBPV por ciudad — ECSC")
print("=" * 60)

percep_ecsc = extraer_ciudad_ecsc(32)  # Cuadro 32: percepción inseguridad ciudad
victim_ecsc = extraer_ciudad_ecsc(5)   # Cuadro 5: victimización personas
percep_ecsc = percep_ecsc.rename(columns={"valor_pct": "percep_pct"})
victim_ecsc = victim_ecsc.rename(columns={"valor_pct": "victim_pct"})

ibpv = percep_ecsc.merge(victim_ecsc, on="ciudad")
ibpv["ibpv"] = ibpv["percep_pct"] - ibpv["victim_pct"]
ibpv = ibpv.sort_values("ibpv", ascending=False).reset_index(drop=True)

print("\nIBPV por ciudad:")
print(ibpv[["ciudad", "percep_pct", "victim_pct", "ibpv"]].to_string(index=False))

ibpv.to_csv(EXPORTS / "ibpv_ecsc_2024.csv", index=False)
print(f"\n  ✓ {EXPORTS / 'ibpv_ecsc_2024.csv'}")

barras_ciudades(
    ibpv, "ciudad", "ibpv",
    titulo="IBPV: Brecha Percepción − Victimización por ciudad (ECSC 2023)",
    etiqueta_y="IBPV (puntos porcentuales)",
    destino=FIGURES_PERCEP / "ibpv_ciudades.png",
    color="#3498DB",
    resaltar="Bogotá D.C.",
)

# Gráfico percepción vs victimización
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(9, 7))
for _, row in ibpv.iterrows():
    color = "#C8102E" if "Bogotá" in row["ciudad"] else "#3498DB"
    ax.scatter(row["victim_pct"], row["percep_pct"],
               color=color, s=80, zorder=3)
    ax.annotate(
        row["ciudad"].replace(" D.C.", ""),
        (row["victim_pct"], row["percep_pct"]),
        textcoords="offset points", xytext=(6, 3), fontsize=8,
    )
# Línea de 45° (IBPV=0)
lim = max(ibpv["percep_pct"].max(), ibpv["victim_pct"].max()) + 5
ax.plot([0, lim], [0, lim], "k--", alpha=0.4, linewidth=1, label="IBPV = 0")
ax.set_xlabel("Victimización (%)")
ax.set_ylabel("Percepción inseguridad ciudad (%)")
ax.set_title("Percepción vs Victimización por ciudad\n(encima de la diagonal = sobreestimación del riesgo)",
             fontweight="bold")
ax.legend()
plt.tight_layout()
path_scatter = FIGURES_PERCEP / "percep_vs_victimizacion.png"
fig.savefig(path_scatter, dpi=150, bbox_inches="tight", facecolor="white")
plt.close(fig)
print(f"  ✓ {path_scatter.name}")


# ============================================================================
# 2. IRET por localidad — EPV 2024
# ============================================================================
print("\n" + "=" * 60)
print("2. IRET por localidad — EPV 2024")
print("=" * 60)

epv = load_epv_2024(verbose=True)

# Filtrar localidades válidas (1-19, excluir Sumapaz=20)
epv_bog = epv[epv[LOC].isin(list(range(1, 20)))].copy()

iret_rows = []
for loc_id, grp in epv_bog.groupby(LOC):
    if len(grp) < 10:
        continue
    # Percepción insegura (P103=2 o P102=2)
    percep_ciudad = prop_ponderada_val(grp, "P103", 2, FEX)
    percep_barrio = prop_ponderada_val(grp, "P102", 2, FEX)
    # Victimización (P203=1)
    victimizacion = prop_ponderada_val(grp, "P203", 1, FEX)
    # Testigo delito (P121=1)
    testigo = prop_ponderada_val(grp, "P121", 1, FEX)
    # Confianza → acudió a Policía (P417=1)
    acudio_policia = prop_ponderada_val(grp, "P417", 1, FEX)

    # IRET = 0.40·Ṽ_terr + 0.30·P̃_barrio + 0.30·P̃_ciudad (min-max, escala 0-1)
    # Ṽ_terr = victimización territorial hogares EPV (proxy de victimización empresarial)
    # La normalización min-max se aplica post-hoc sobre todas las localidades
    iret_val = float(np.nanmean([percep_ciudad, victimizacion]))  # provisional; se reemplaza abajo

    # IBPV_localidad = percep - victimizacion (en pp)
    ibpv_loc = (percep_ciudad - victimizacion) * 100 if not (
        np.isnan(percep_ciudad) or np.isnan(victimizacion)) else float("nan")

    iret_rows.append({
        "localidad_id": int(loc_id),
        "localidad_nombre": LOCALIDAD_NOMBRE.get(int(loc_id), f"Loc-{loc_id}"),
        "n_encuestados": len(grp),
        "percep_ciudad_pct": round(percep_ciudad * 100, 2)
            if not np.isnan(percep_ciudad) else float("nan"),
        "percep_barrio_pct": round(percep_barrio * 100, 2)
            if not np.isnan(percep_barrio) else float("nan"),
        "victimizacion_pct": round(victimizacion * 100, 2)
            if not np.isnan(victimizacion) else float("nan"),
        "testigo_pct": round(testigo * 100, 2)
            if not np.isnan(testigo) else float("nan"),
        "acudio_policia_pct": round(acudio_policia * 100, 2)
            if not np.isnan(acudio_policia) else float("nan"),
        "ibpv_localidad_pp": round(ibpv_loc, 2),
        "iret": round(iret_val, 4),
    })

iret_df = pd.DataFrame(iret_rows).sort_values("iret", ascending=False).reset_index(drop=True)

# Aplicar fórmula IRET = 0.40·Ṽ_terr + 0.30·P̃_barrio + 0.30·P̃_ciudad
# con normalización min-max sobre las 19 localidades, resultado en escala 0-100
def _minmax(s: pd.Series) -> pd.Series:
    lo, hi = s.min(), s.max()
    return (s - lo) / (hi - lo) if hi > lo else s * 0.0

iret_df["iret"] = (
    0.40 * _minmax(iret_df["victimizacion_pct"])
    + 0.30 * _minmax(iret_df["percep_barrio_pct"])
    + 0.30 * _minmax(iret_df["percep_ciudad_pct"])
) * 100
iret_df["iret"] = iret_df["iret"].round(1)
iret_df = iret_df.sort_values("iret", ascending=False).reset_index(drop=True)
print(f"\nIRET por localidad ({len(iret_df)} localidades):")
print(iret_df[["localidad_nombre", "percep_ciudad_pct",
               "victimizacion_pct", "ibpv_localidad_pp", "iret"]].to_string(index=False))

iret_df.to_csv(EXPORTS / "iret_por_localidad_2024.csv", index=False)
print(f"\n  ✓ {EXPORTS / 'iret_por_localidad_2024.csv'}")

barras_ciudades(
    iret_df, "localidad_nombre", "percep_ciudad_pct",
    titulo="Percepción inseguridad por localidad — EPV 2024 (con FEX)",
    etiqueta_y="% percibe ciudad como insegura",
    destino=FIGURES_PERCEP / "iret_localidades.png",
    color="#E74C3C",
    resaltar=None,
)

# Correlación IBPV localidad vs acudió a policía (proxy confianza)
iret_clean = iret_df.dropna(subset=["ibpv_localidad_pp", "acudio_policia_pct"])
if len(iret_clean) >= 4:
    res = pearson_ic(iret_clean["acudio_policia_pct"], iret_clean["ibpv_localidad_pp"])
    print(f"\n  r(Confianza policía, IBPV) = {res['r']:.3f}, p={res['p']:.4f}")

    dispersion_correlacion(
        iret_clean["acudio_policia_pct"],
        iret_clean["ibpv_localidad_pp"],
        etiquetas=iret_clean["localidad_nombre"].tolist(),
        titulo="Confianza policial vs IBPV por localidad — EPV 2024",
        etiqueta_x="% acudió a la Policía (proxy confianza)",
        etiqueta_y="IBPV (percepción − victimización, pp)",
        destino=FIGURES_PERCEP / "confianza_vs_ibpv.png",
        r=res["r"], p=res["p"],
    )

print("\n✓ Análisis 02 completado.")
