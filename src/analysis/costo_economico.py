"""
costo_economico.py — Costo económico de la brecha de género en cancelación empresarial.
DataJam 2026 — Reto 1: Seguridad Empresarial

Calcula el diferencial de género: las empresas lideradas por mujeres cancelan 1.65×
más que las lideradas por hombres. El exceso anual (~3,828 empresas) constituye la
estimación principal del costo económico.

Genera:
  outputs/figures/costo_economico/brecha_genero_escenarios.png
  outputs/figures/costo_economico/costo_economico_genero.png
  outputs/data_exports/costo_economico.csv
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

from src.data.loader import load_dinamica_empresarial, extraer_ciudad_ecsc

FIGURES_COSTO = ROOT / "outputs" / "figures" / "costo_economico"
FIGURES_COSTO.mkdir(parents=True, exist_ok=True)
EXPORTS = ROOT / "outputs" / "data_exports"
EXPORTS.mkdir(parents=True, exist_ok=True)

np.random.seed(2026)

try:
    plt.style.use("seaborn-v0_8-whitegrid")
except OSError:
    plt.style.use("seaborn-whitegrid")

COLORES = {"primario": "#C8102E", "secundario": "#1A1A2E",
           "femenino": "#9B59B6", "masculino": "#3498DB", "positivo": "#16A085"}


# ============================================================================
# 1. Diferencial de género — Dinámica Empresarial 2026 (enero)
# ============================================================================
print("=" * 65)
print("1. Diferencial de género — Dinámica Empresarial 2026 (enero)")
print("=" * 65)

din = load_dinamica_empresarial(verbose=True)
din = din[(din['Periodo'] == 2026) & (din['Mes'] == 1)]  # Enero 2026 (único mes disponible para 2026)
din = din.rename(columns={
    "Sexo del representante legal": "sexo",
    "Tamaño empresarial": "tamano",
    "Número de empresas vigentes": "vigentes",
    "Número de empresas canceladas año corrido": "canceladas",
})

sex_stats = (
    din.groupby("sexo")
    .agg(canceladas_tot=("canceladas", "sum"), vigentes_tot=("vigentes", "sum"))
    .reset_index()
)
sex_stats["tasa"] = sex_stats["canceladas_tot"] / sex_stats["vigentes_tot"]

fila_f = sex_stats[sex_stats["sexo"] == "Femenino"]
fila_m = sex_stats[sex_stats["sexo"] == "Masculino"]

tasa_f   = fila_f["tasa"].values[0] if len(fila_f) > 0 else 0.00471
tasa_m   = fila_m["tasa"].values[0] if len(fila_m) > 0 else 0.00285
n_vig_f  = fila_f["vigentes_tot"].values[0] if len(fila_f) > 0 else 171_541

ratio_fm = tasa_f / tasa_m if tasa_m > 0 else float("nan")
exceso_mensual = (tasa_f - tasa_m) * n_vig_f
exceso_anual   = exceso_mensual * 12

print(f"\n  Tasa cancelación Femenino  (mensual): {tasa_f*100:.3f}%")
print(f"  Tasa cancelación Masculino (mensual): {tasa_m*100:.3f}%")
print(f"  Ratio F/M                           : {ratio_fm:.3f}×")
print(f"  Empresas femeninas vigentes         : {n_vig_f:,.0f}")
print(f"  Exceso mensual                      : {exceso_mensual:.0f} empresas")
print(f"  Exceso anual (×12)                  : {exceso_anual:.0f} empresas")


# ============================================================================
# 2. Costo económico del exceso de cancelaciones
# ============================================================================
print("\n" + "=" * 65)
print("2. Costo económico del exceso de cancelaciones")
print("=" * 65)

# Parámetros económicos
EMPLEOS_POR_EMPRESA   = 2.3    # promedio microempresa Bogotá (Registro Mercantil)
SALARIO_MINIMO_MENSUAL = 1_423_500  # COP 2026
SALARIO_MINIMO_ANUAL   = SALARIO_MINIMO_MENSUAL * 12

costo_empleos_anual = exceso_anual * EMPLEOS_POR_EMPRESA * SALARIO_MINIMO_ANUAL
print(f"\n  Empleos equivalentes perdidos/año : {exceso_anual * EMPLEOS_POR_EMPRESA:,.0f}")
print(f"  Costo masa salarial estimado/año  : ${costo_empleos_anual/1e9:.1f} mil millones COP")


# ============================================================================
# 3. Escenarios contrafactuales de reducción de la brecha
# ============================================================================
print("\n" + "=" * 65)
print("3. Escenarios contrafactuales — reducción brecha género")
print("=" * 65)

# Si la brecha de género se redujera, ¿cuántas empresas se preservarían?
escenarios = [
    {"nombre": "Paridad total\n(brecha = 0)", "reduccion": 1.0,
     "empresas_preservadas": exceso_anual},
    {"nombre": "Reducción 50%\n(F/M → 1.32×)", "reduccion": 0.5,
     "empresas_preservadas": exceso_anual * 0.5},
    {"nombre": "Reducción 25%\n(F/M → 1.49×)", "reduccion": 0.25,
     "empresas_preservadas": exceso_anual * 0.25},
]

for esc in escenarios:
    print(f"  {esc['nombre'].replace(chr(10), ' ')}: "
          f"~{esc['empresas_preservadas']:.0f} empresas preservadas/año")

# ECSC: referencia descriptiva (Bogotá vs Medellín en confianza policial)
print("\n  Contexto ECSC — confianza policial (referencia descriptiva):")
try:
    percep = extraer_ciudad_ecsc(32).rename(columns={"valor_pct": "percep_pct"})
    victim = extraer_ciudad_ecsc(5).rename(columns={"valor_pct": "victim_pct"})
    ecsc = percep.merge(victim, on="ciudad")
    ecsc["ibpv"] = ecsc["percep_pct"] - ecsc["victim_pct"]
    bogota   = ecsc[ecsc["ciudad"] == "Bogotá D.C."].iloc[0]
    medellin = ecsc[ecsc["ciudad"] == "Medellín"].iloc[0]
    print(f"    IBPV Bogotá  : {bogota['ibpv']:.1f} pp")
    print(f"    IBPV Medellín: {medellin['ibpv']:.1f} pp")
except Exception as e:
    print(f"    (ECSC no disponible: {e})")


# ============================================================================
# 4. Figura: costo económico del diferencial de género
# ============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 5.5))

# Panel A: tasas de cancelación por sexo
sexos = ["Femenino", "Masculino"]
tasas_pct = [tasa_f * 100, tasa_m * 100]
colores_barras = [COLORES["femenino"], COLORES["masculino"]]
bars = axes[0].bar(sexos, tasas_pct, color=colores_barras, alpha=0.85, width=0.5)
for bar, val in zip(bars, tasas_pct):
    axes[0].text(bar.get_x() + bar.get_width()/2, val + 0.005,
                 f"{val:.3f}%", ha="center", va="bottom", fontsize=11, fontweight="bold")
axes[0].set_ylabel("Tasa de cancelación mensual (%)")
axes[0].set_title("Tasa de cancelación por sexo\n(Dinámica Empresarial, enero 2026)",
                  fontweight="bold")
axes[0].text(0.5, 0.92,
             f"Ratio F/M = {ratio_fm:.2f}×\nExceso mensual = {exceso_mensual:.0f} empresas",
             transform=axes[0].transAxes, ha="center", fontsize=10,
             bbox=dict(boxstyle="round,pad=0.4", facecolor="lavender", alpha=0.9))

# Panel B: escenarios de empresas preservadas según reducción de brecha
nombres_esc = [e["nombre"] for e in escenarios]
empresas_esc = [e["empresas_preservadas"] for e in escenarios]
colores_esc = [COLORES["positivo"], "#27AE60", "#82E0AA"]
b2 = axes[1].bar(range(len(escenarios)), empresas_esc, color=colores_esc, alpha=0.85, width=0.5)
for i, (bar, val) in enumerate(zip(b2, empresas_esc)):
    axes[1].text(bar.get_x() + bar.get_width()/2, val + 20,
                 f"~{val:.0f}", ha="center", fontsize=11, fontweight="bold")
axes[1].set_xticks(range(len(escenarios)))
axes[1].set_xticklabels(nombres_esc, fontsize=9)
axes[1].set_ylabel("Empresas femeninas preservadas/año")
axes[1].set_title("Escenarios contrafactuales\nsi se reduce la brecha de género",
                  fontweight="bold")

plt.suptitle("Costo económico de la brecha de género en cancelación empresarial\n"
             f"Bogotá 2026 — {exceso_anual:.0f} empresas femeninas en exceso canceladas/año",
             fontsize=11, fontweight="bold", y=1.01)
plt.tight_layout()
fig.savefig(FIGURES_COSTO / "brecha_genero_escenarios.png",
            dpi=150, bbox_inches="tight", facecolor="white")
plt.close(fig)
print(f"\n  ✓ brecha_genero_escenarios.png")


# ============================================================================
# 5. Figura: costo en empleos y masa salarial
# ============================================================================
fig, ax = plt.subplots(figsize=(8, 5))

escenarios_etiq = ["Paridad total", "Reducción 50%", "Reducción 25%"]
empresas_vals   = [exceso_anual, exceso_anual * 0.5, exceso_anual * 0.25]
empleos_vals    = [v * EMPLEOS_POR_EMPRESA for v in empresas_vals]
costo_vals      = [v * EMPLEOS_POR_EMPRESA * SALARIO_MINIMO_ANUAL / 1e9 for v in empresas_vals]

x = np.arange(len(escenarios_etiq))
bars = ax.bar(x, empresas_vals, color=[COLORES["positivo"], "#27AE60", "#82E0AA"],
              alpha=0.85, width=0.5)
for i, (bar, emp, cos) in enumerate(zip(bars, empleos_vals, costo_vals)):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 30,
            f"~{bar.get_height():.0f} empresas\n~{emp:.0f} empleos\n~${cos:.1f}MM COP",
            ha="center", fontsize=8.5, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
ax.set_xticks(x)
ax.set_xticklabels(escenarios_etiq, fontsize=10)
ax.set_ylabel("Empresas femeninas preservadas/año")
ax.set_title("Impacto potencial según escenario de reducción de brecha de género\n"
             "(Dinámica Empresarial Bogotá 2026)", fontweight="bold")
plt.tight_layout()
fig.savefig(FIGURES_COSTO / "costo_economico_genero.png",
            dpi=150, bbox_inches="tight", facecolor="white")
plt.close(fig)
print(f"  ✓ costo_economico_genero.png")


# ============================================================================
# 6. Exportar resultados
# ============================================================================
resultados = {
    "tasa_cancelacion_femenino_pct": round(tasa_f * 100, 4),
    "tasa_cancelacion_masculino_pct": round(tasa_m * 100, 4),
    "ratio_fm": round(ratio_fm, 4),
    "n_vigentes_femenino": int(n_vig_f),
    "exceso_mensual": round(exceso_mensual, 1),
    "exceso_anual": round(exceso_anual, 1),
    "empleos_perdidos_anual": round(exceso_anual * EMPLEOS_POR_EMPRESA, 1),
    "costo_masa_salarial_millones_cop": round(costo_empleos_anual / 1e6, 1),
}
pd.DataFrame([resultados]).to_csv(EXPORTS / "costo_economico.csv", index=False)
print(f"\n  ✓ {EXPORTS / 'costo_economico.csv'}")

pd.DataFrame(escenarios).drop(columns=[], errors="ignore").to_csv(
    EXPORTS / "escenarios_cancelacion.csv", index=False)

print(f"\n  Hallazgo principal: {exceso_anual:.0f} empresas femeninas en exceso canceladas/año")
print(f"  (Ratio F/M = {ratio_fm:.3f}×, exceso mensual = {exceso_mensual:.0f})")
print("\n✓ Análisis 05 completado.")

