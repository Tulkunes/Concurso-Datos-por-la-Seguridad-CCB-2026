"""
dimension_genero.py — Análisis de género en seguridad y tejido empresarial.
DataJam 2026 — Reto 1: Seguridad Empresarial

Fuentes: Dinámica Empresarial 2026, EPV 2024, Encuesta Género 2025.

Genera:
  outputs/figures/genero/cancelacion_por_genero.png
  outputs/figures/genero/tamano_por_genero.png
  outputs/figures/genero/indicadores_genero_2025.png
  outputs/data_exports/genero_empresas.csv
"""

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

ROOT = Path(__file__).parent.parent.parent
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.data.loader import load_dinamica_empresarial, load_epv_2024, load_genero_2025
from src.utils.stats import prop_ponderada_val, pearson_ic, ratio_tasas

FIGURES_GEN = ROOT / "outputs" / "figures" / "genero"
FIGURES_GEN.mkdir(parents=True, exist_ok=True)
EXPORTS = ROOT / "outputs" / "data_exports"
EXPORTS.mkdir(parents=True, exist_ok=True)

try:
    plt.style.use("seaborn-v0_8-whitegrid")
except OSError:
    plt.style.use("seaborn-whitegrid")

COLORES = {"femenino": "#9B59B6", "masculino": "#3498DB",
           "primario": "#C8102E", "neutro": "#95A5A6"}

FEX = "FACTOR"


# ============================================================================
# 1. Dinámica Empresarial — cancelación por sexo y tamaño
# ============================================================================
print("=" * 65)
print("1. Dinámica Empresarial — cancelación por sexo y tamaño")
print("=" * 65)

din = load_dinamica_empresarial(verbose=True)
din = din.rename(columns={
    "Sexo del representante legal": "sexo",
    "Tamaño empresarial": "tamano",
    "Número de empresas vigentes": "vigentes",
    "Número de empresas creadas año corrido": "creadas",
    "Número de empresas canceladas año corrido": "canceladas",
    "Localidad": "localidad",
    "Periodo": "periodo",
})
din = din[(din['periodo'] == 2026) & (din['Mes'] == 1)]  # Enero 2026 (único mes disponible para 2026)

# Resumen global por sexo
sex_global = (
    din.groupby("sexo")
    .agg(canceladas_tot=("canceladas", "sum"),
         vigentes_tot=("vigentes", "sum"))
    .reset_index()
)
sex_global["tasa_cancel"] = sex_global["canceladas_tot"] / sex_global["vigentes_tot"] * 100
print("\n  Cancelación global por sexo:")
print(sex_global.to_string(index=False))

fila_f = sex_global[sex_global["sexo"] == "Femenino"]
fila_m = sex_global[sex_global["sexo"] == "Masculino"]

ratio_cancel = float("nan")
exceso = float("nan")
if len(fila_f) > 0 and len(fila_m) > 0:
    n_cancel_f = fila_f["canceladas_tot"].values[0]
    n_cancel_m = fila_m["canceladas_tot"].values[0]
    n_vig_f    = fila_f["vigentes_tot"].values[0]
    n_vig_m    = fila_m["vigentes_tot"].values[0]
    tasa_f = n_cancel_f / n_vig_f
    tasa_m = n_cancel_m / n_vig_m
    ratio_cancel = tasa_f / tasa_m if tasa_m > 0 else float("nan")
    exceso = (tasa_f - tasa_m) * n_vig_f
    print(f"\n  Tasa Femenino : {tasa_f:.4f} ({tasa_f*100:.2f}%)")
    print(f"  Tasa Masculino: {tasa_m:.4f} ({tasa_m*100:.2f}%)")
    print(f"  Ratio F/M     : {ratio_cancel:.3f}×")
    print(f"  Exceso cancelaciones por efecto género: {exceso:.0f}")

# Resumen por sexo × tamaño
sex_tam = (
    din.groupby(["sexo", "tamano"])
    .agg(canceladas_tot=("canceladas", "sum"),
         vigentes_tot=("vigentes", "sum"))
    .reset_index()
)
sex_tam["tasa_cancel"] = sex_tam["canceladas_tot"] / sex_tam["vigentes_tot"] * 100
print("\n  Cancelación por sexo × tamaño:")
print(sex_tam.to_string(index=False))


# ============================================================================
# 2. Figura: tasas de cancelación por sexo y tamaño
# ============================================================================
TAMANOS_ORD = ["Microempresa", "Pequeña", "Mediana", "Grande"]
sex_tam_f = sex_tam[sex_tam["sexo"] == "Femenino"].set_index("tamano")["tasa_cancel"]
sex_tam_m = sex_tam[sex_tam["sexo"] == "Masculino"].set_index("tamano")["tasa_cancel"]

categorias = [t for t in TAMANOS_ORD if t in sex_tam_f.index or t in sex_tam_m.index]
vals_f = [sex_tam_f.get(t, float("nan")) for t in categorias]
vals_m = [sex_tam_m.get(t, float("nan")) for t in categorias]

fig, ax = plt.subplots(figsize=(9, 6))
x = np.arange(len(categorias))
w = 0.35
b1 = ax.bar(x - w/2, vals_f, w, label="Femenino", color=COLORES["femenino"])
b2 = ax.bar(x + w/2, vals_m, w, label="Masculino", color=COLORES["masculino"])
for bar in list(b1) + list(b2):
    h = bar.get_height()
    if not np.isnan(h) and h > 0:
        ax.text(bar.get_x() + bar.get_width()/2, h + 0.01,
                f"{h:.2f}%", ha="center", va="bottom", fontsize=8.5)
ax.set_xticks(x)
ax.set_xticklabels(categorias)
ax.set_ylabel("Tasa de cancelación (%)")
ax.set_title("Tasa de cancelación empresarial por sexo y tamaño\n(Dinámica Empresarial Bogotá 2026)",
             fontweight="bold")
ax.legend()
if not np.isnan(ratio_cancel):
    ax.text(0.98, 0.97,
            f"Ratio F/M (global) = {ratio_cancel:.2f}×\n"
            f"Exceso cancels = {exceso:.0f} empresas",
            transform=ax.transAxes, ha="right", va="top", fontsize=9,
            bbox=dict(boxstyle="round,pad=0.4", facecolor="white", alpha=0.8))
plt.tight_layout()
fig.savefig(FIGURES_GEN / "cancelacion_por_genero.png",
            dpi=150, bbox_inches="tight", facecolor="white")
plt.close(fig)
print(f"\n  ✓ cancelacion_por_genero.png")


# ============================================================================
# 3. EPV 2024 — Correlación Confianza×Denuncia por sexo (por localidad)
# ============================================================================
print("\n" + "=" * 65)
print("3. EPV 2024 — Confianza policial × Denuncia por sexo")
print("=" * 65)

epv = load_epv_2024(verbose=True)
epv_bog = epv[epv["LOCALIDAD"].isin(list(range(1, 20)))].copy()

# Proxy confianza = acudió a policía (P417=1)
# Proxy denuncia = hay sub-módulo de denuncia en EPV (buscar columnas)
denuncia_col = None
for col in ["P2141", "P2042", "P207", "P206"]:
    if col in epv_bog.columns:
        denuncia_col = col
        print(f"  Columna denuncia encontrada: {denuncia_col}")
        break

LOCALIDAD_NOMBRE = {
    1: "Usaquén", 2: "Chapinero", 3: "Santa Fe", 4: "San Cristóbal",
    5: "Usme", 6: "Tunjuelito", 7: "Bosa", 8: "Kennedy", 9: "Fontibón",
    10: "Engativá", 11: "Suba", 12: "Barrios Unidos", 13: "Teusaquillo",
    14: "Los Mártires", 15: "Antonio Nariño", 16: "Puente Aranda",
    17: "La Candelaria", 18: "Rafael Uribe Uribe", 19: "Ciudad Bolívar",
}

loc_gen_rows = []
for loc_id, grp in epv_bog.groupby("LOCALIDAD"):
    if len(grp) < 10:
        continue
    policia_total = prop_ponderada_val(grp, "P417", 1, FEX)
    # Por sexo
    for sexo_code, sexo_lbl in [(1, "Hombre"), (2, "Mujer")]:
        sub = grp[grp["SEXO"] == sexo_code]
        if len(sub) < 5:
            continue
        policia_sx = prop_ponderada_val(sub, "P417", 1, FEX)
        percep_sx  = prop_ponderada_val(sub, "P103", 2, FEX)
        vic_sx     = prop_ponderada_val(sub, "P203", 1, FEX)
        row = {
            "localidad_id": int(loc_id),
            "localidad": LOCALIDAD_NOMBRE.get(int(loc_id), f"L{loc_id}"),
            "sexo": sexo_lbl,
            "confianza_policia_pct": policia_sx * 100 if not np.isnan(policia_sx) else float("nan"),
            "percep_inseg_pct": percep_sx * 100 if not np.isnan(percep_sx) else float("nan"),
            "victimizacion_pct": vic_sx * 100 if not np.isnan(vic_sx) else float("nan"),
        }
        if denuncia_col:
            victims_sx = sub[sub["P203"] == 1]
            if len(victims_sx) >= 3:
                den_sx = prop_ponderada_val(victims_sx, denuncia_col, 1, FEX)
                row["denuncia_pct"] = den_sx * 100 if not np.isnan(den_sx) else float("nan")
            else:
                row["denuncia_pct"] = float("nan")
        loc_gen_rows.append(row)

loc_gen_df = pd.DataFrame(loc_gen_rows)

# Correlación confianza × denuncia por sexo
if denuncia_col and "denuncia_pct" in loc_gen_df.columns:
    for sexo in ["Mujer", "Hombre"]:
        sub_s = loc_gen_df[loc_gen_df["sexo"] == sexo].dropna(
            subset=["confianza_policia_pct", "denuncia_pct"])
        if len(sub_s) >= 4:
            r_cd = pearson_ic(sub_s["confianza_policia_pct"], sub_s["denuncia_pct"])
            print(f"  r(Confianza, Denuncia) {sexo}: {r_cd['r']:.3f}, "
                  f"p={r_cd['p']:.4f}, n={r_cd['n']}")
else:
    print("  ⚠️  Columna de denuncia no disponible; correlación confianza×denuncia no calculada")

# Exportar
loc_gen_df.to_csv(EXPORTS / "genero_localidad_epv2024.csv", index=False)


# ============================================================================
# 4. Encuesta Género 2025 — indicadores clave
# ============================================================================
print("\n" + "=" * 65)
print("4. Encuesta Género 2025 — indicadores")
print("=" * 65)

gen = load_genero_2025(verbose=True)
FEX_GEN = "FACTOR DE EXPANSIÓN"

# Los indicadores del informe son SOLO para mujeres (genero_cod=2)
COL_GENERO = "Usted se identifica como"  # 1=Hombre, 2=Mujer, 3=Otro
if COL_GENERO in gen.columns:
    gen_mujeres = gen[gen[COL_GENERO] == 2].copy()
    print(f"  n mujeres (genero_cod=2): {len(gen_mujeres):,} de {len(gen):,} total")
else:
    gen_mujeres = gen.copy()
    print(f"  ⚠️  Columna '{COL_GENERO}' no encontrada — usando dataset completo")

COL_CUIDADO = "P5. ¿Dedica tiempo semanalmente a las siguientes actividades de cuidado en el hogar sin que le paguen por ello (incluyendo fines de semana)?"
COL_IRRESP  = "P56. ¿Se ha sentido irrespetado(a) en la calle o transporte público con comentarios inapropiados relacionados con el hecho de ser_____?"
COL_CUENTA  = "P25. ¿Tiene o ha tenido cuenta de ahorros o corriente en una entidad bancaria?"

indicadores = []
for nombre, col, val_si, claim in [
    ("Actividades cuidado (P5=1)",       COL_CUIDADO, 1, 81.4),
    ("Irrespeto calle/transporte (P56=1)", COL_IRRESP, 1, 41.5),
    ("Cuenta bancaria (P25=1)",            COL_CUENTA, 1, 61.4),
]:
    if col in gen_mujeres.columns and FEX_GEN in gen_mujeres.columns:
        pct = prop_ponderada_val(gen_mujeres, col, val_si, FEX_GEN) * 100
        print(f"  {nombre}: {pct:.1f}%  (informe: {claim}%)")
        indicadores.append({"indicador": nombre, "valor_calculado": pct, "valor_informe": claim})
    else:
        print(f"  ⚠️  No encontrada: {col[:50]}...")

if indicadores:
    ind_df = pd.DataFrame(indicadores)
    fig, ax = plt.subplots(figsize=(8, 5))
    x = np.arange(len(ind_df))
    w = 0.35
    ax.bar(x - w/2, ind_df["valor_informe"], w, label="Informe", color=COLORES["neutro"])
    ax.bar(x + w/2, ind_df["valor_calculado"], w, label="Calculado", color=COLORES["femenino"])
    ax.set_xticks(x)
    ax.set_xticklabels(
        [i.split("(")[0].strip() for i in ind_df["indicador"]], wrap=True
    )
    ax.set_ylabel("Porcentaje (%)")
    ax.set_title("Indicadores Encuesta Género 2025 — solo mujeres (con FEX)", fontweight="bold")
    ax.legend()
    for bar in ax.patches:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + 0.5,
                f"{h:.1f}%", ha="center", fontsize=9)
    plt.tight_layout()
    fig.savefig(FIGURES_GEN / "indicadores_genero_2025.png",
                dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    ind_df.to_csv(EXPORTS / "genero_empresas.csv", index=False)
    print(f"\n  ✓ indicadores_genero_2025.png")

print("\n✓ Análisis 04 completado.")
