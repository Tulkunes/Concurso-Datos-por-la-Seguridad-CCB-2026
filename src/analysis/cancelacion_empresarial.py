"""
cancelacion_empresarial.py — Correlaciones entre inseguridad y cancelación.
DataJam 2026 — Reto 1: Seguridad Empresarial

Cruza EPV 2024 (percepción/victimización por localidad) con Dinámica Empresarial
(tasa de cancelación por localidad) para verificar los claims del informe.

Genera:
  outputs/figures/cancelacion/percep_vs_cancelacion.png
  outputs/figures/cancelacion/victimizacion_vs_cancelacion.png
  outputs/data_exports/correlaciones_cancelacion.csv
"""

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

ROOT = Path(__file__).parent.parent.parent
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
from scipy.stats import spearmanr, kendalltau

from src.data.loader import load_epv_2024, load_dinamica_empresarial
from src.utils.stats import prop_ponderada_val, pearson_ic
from src.viz.plots import dispersion_correlacion

FIGURES_CANCEL = ROOT / "outputs" / "figures" / "cancelacion"
FIGURES_CANCEL.mkdir(parents=True, exist_ok=True)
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

LOCALIDAD_CODIGO = {v: k for k, v in LOCALIDAD_NOMBRE.items()}

LOCALIDADES_BOGOTA = list(LOCALIDAD_NOMBRE.values())


# ============================================================================
# 1. EPV 2024: métricas por localidad
# ============================================================================
print("=" * 60)
print("1. EPV 2024 — métricas por localidad")
print("=" * 60)

epv = load_epv_2024(verbose=True)
epv_bog = epv[epv[LOC].isin(list(range(1, 20)))].copy()

loc_rows = []
for loc_id, grp in epv_bog.groupby(LOC):
    if len(grp) < 10:
        continue
    percep = prop_ponderada_val(grp, "P103", 2, FEX)
    victima = prop_ponderada_val(grp, "P203", 1, FEX)
    policia = prop_ponderada_val(grp, "P417", 1, FEX)
    loc_rows.append({
        "loc_id": int(loc_id),
        "localidad": LOCALIDAD_NOMBRE.get(int(loc_id), f"Loc-{loc_id}"),
        "percep_inseg_pct": percep * 100 if not np.isnan(percep) else float("nan"),
        "victimizacion_pct": victima * 100 if not np.isnan(victima) else float("nan"),
        "confianza_policia_pct": policia * 100 if not np.isnan(policia) else float("nan"),
    })

loc_epv = pd.DataFrame(loc_rows)
print(f"\n  Localidades EPV válidas: {len(loc_epv)}")


# ============================================================================
# 2. Dinámica Empresarial: tasa de cancelación por localidad
# ============================================================================
print("\n" + "=" * 60)
print("2. Dinámica Empresarial — tasa cancelación por localidad")
print("=" * 60)

din = load_dinamica_empresarial(verbose=True)
din = din[(din['Periodo'] == 2026) & (din['Mes'] == 1)]  # Enero 2026 (único mes disponible para 2026)
din = din.rename(columns={
    "Localidad": "localidad",
    "Sexo del representante legal": "sexo",
    "Tamaño empresarial": "tamano",
    "Número de empresas vigentes": "vigentes",
    "Número de empresas canceladas año corrido": "canceladas",
})
din_bog = din[din["localidad"].isin(LOCALIDADES_BOGOTA)].copy()

loc_cancel = (
    din_bog.groupby("localidad")
    .agg(canceladas_sum=("canceladas", "sum"), vigentes_sum=("vigentes", "sum"))
    .reset_index()
)
loc_cancel["tasa_cancelacion"] = (
    loc_cancel["canceladas_sum"] / loc_cancel["vigentes_sum"] * 100
)
loc_cancel = loc_cancel.dropna(subset=["tasa_cancelacion"])
print(f"\n  Localidades con datos cancelación: {len(loc_cancel)}")


# ============================================================================
# 3. Merge y correlaciones
# ============================================================================
print("\n" + "=" * 60)
print("3. Correlaciones Percepción/Victimización × Cancelación")
print("=" * 60)

merged = loc_cancel.merge(loc_epv, on="localidad", how="inner")
print(f"\n  Localidades en merge: {len(merged)}")
print(merged[["localidad", "tasa_cancelacion",
              "percep_inseg_pct", "victimizacion_pct"]].to_string(index=False))

resultados = []

if len(merged) >= 4:
    # r(Percepción, Cancelación)
    r_pc = pearson_ic(merged["percep_inseg_pct"], merged["tasa_cancelacion"])
    print(f"\n  r(Percepción inseguridad, Cancelación) = {r_pc['r']:.3f}, "
          f"p = {r_pc['p']:.4f}, n = {r_pc['n']}")
    print(f"  IC 95%: [{r_pc['ic_inf']:.3f}, {r_pc['ic_sup']:.3f}]")
    resultados.append({"correlacion": "Percepcion_Cancelacion", **r_pc})

    # r(Victimización, Cancelación)
    r_vc = pearson_ic(merged["victimizacion_pct"], merged["tasa_cancelacion"])
    print(f"\n  r(Victimización, Cancelación) = {r_vc['r']:.3f}, "
          f"p = {r_vc['p']:.4f}, n = {r_vc['n']}")
    print(f"  IC 95%: [{r_vc['ic_inf']:.3f}, {r_vc['ic_sup']:.3f}]")
    resultados.append({"correlacion": "Victimizacion_Cancelacion", **r_vc})

    # r(Confianza policial, Cancelación)
    r_cc = pearson_ic(merged["confianza_policia_pct"], merged["tasa_cancelacion"])
    print(f"\n  r(Confianza policial, Cancelación) = {r_cc['r']:.3f}, "
          f"p = {r_cc['p']:.4f}, n = {r_cc['n']}")
    resultados.append({"correlacion": "Confianza_Cancelacion", **r_cc})

    # --- Verificación no paramétrica (robustez con n=12) ---
    df_clean_pc = pd.DataFrame({
        "x": merged["percep_inseg_pct"],
        "y": merged["tasa_cancelacion"]
    }).dropna()
    rho_percep, p_spearman_percep = spearmanr(df_clean_pc["x"], df_clean_pc["y"])
    tau_percep, p_kendall_percep  = kendalltau(df_clean_pc["x"], df_clean_pc["y"])
    print(f"\n  [No paramétrico] Spearman r(Percepción, Cancelación) = {rho_percep:.3f}, "
          f"p = {p_spearman_percep:.4f}")
    print(f"  [No paramétrico] Kendall τ(Percepción, Cancelación)  = {tau_percep:.3f}, "
          f"p = {p_kendall_percep:.4f}")

    # Figuras
    dispersion_correlacion(
        merged["percep_inseg_pct"], merged["tasa_cancelacion"],
        etiquetas=merged["localidad"].tolist(),
        titulo="Percepción inseguridad vs Tasa cancelación por localidad\nEPV 2024 + Dinámica Empresarial 2026",
        etiqueta_x="% percibe ciudad como insegura (EPV 2024, con FEX)",
        etiqueta_y="Tasa cancelación empresas (%)",
        destino=FIGURES_CANCEL / "percep_vs_cancelacion.png",
        r=r_pc["r"], p=r_pc["p"],
    )

    dispersion_correlacion(
        merged["victimizacion_pct"], merged["tasa_cancelacion"],
        etiquetas=merged["localidad"].tolist(),
        titulo="Victimización vs Tasa cancelación por localidad\nEPV 2024 + Dinámica Empresarial 2026",
        etiqueta_x="% victimizados (EPV 2024, con FEX)",
        etiqueta_y="Tasa cancelación empresas (%)",
        destino=FIGURES_CANCEL / "victimizacion_vs_cancelacion.png",
        r=r_vc["r"], p=r_vc["p"],
    )
else:
    print(f"  ⚠️  Solo {len(merged)} localidades en el merge — insuficiente para correlaciones")
    r_pc = r_vc = r_cc = {"r": float("nan"), "p": float("nan"), "n": 0}

# Exportar
merged.to_csv(EXPORTS / "correlaciones_cancelacion.csv", index=False)
if resultados:
    pd.DataFrame(resultados).to_csv(EXPORTS / "pearson_correlaciones.csv", index=False)
print(f"\n  ✓ {EXPORTS / 'correlaciones_cancelacion.csv'}")
print("\n✓ Análisis 03 completado.")
