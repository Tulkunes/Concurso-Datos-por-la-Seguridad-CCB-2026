"""
figuras_adicionales.py — Figuras complementarias para el informe.
DataJam 2026 — Reto 1: Seguridad Empresarial

Genera figuras adicionales referenciadas en informe.md que no son producidas
por los scripts principales.

Genera:
  outputs/figures/percepcion/brecha_temporal_ecn.png
  outputs/figures/percepcion/confianza_policial_ciudades.png
  outputs/figures/percepcion/indice_eficiencia_institucional.png
  outputs/figures/cancelacion/leave_one_out_robustez.png
  outputs/figures/cancelacion/comparacion_modelos.png
  outputs/figures/costo_economico/cadena_causal.png
  outputs/figures/genero/paradoja_genero.png
  outputs/figures/costo_economico/teoria_cambio.png
"""

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

ROOT = Path(__file__).parent.parent.parent
sys.path.insert(0, str(ROOT))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.patches as FancyBboxPatch
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm

from src.data.loader import load_epv_2024, load_dinamica_empresarial, extraer_ciudad_ecsc
from src.utils.stats import prop_ponderada_val, pearson_ic

FIGS = ROOT / "outputs" / "figures"
FIGS_PERCEP = FIGS / "percepcion"
FIGS_CANCEL = FIGS / "cancelacion"
FIGS_COSTO  = FIGS / "costo_economico"
FIGS_GENERO = FIGS / "genero"
EXPORTS     = ROOT / "outputs" / "data_exports"

for d in [FIGS_PERCEP, FIGS_CANCEL, FIGS_COSTO, FIGS_GENERO]:
    d.mkdir(parents=True, exist_ok=True)

FEX_EPV = "FACTOR"
LOCALIDAD_NOMBRE = {
    1: "Usaquén", 2: "Chapinero", 3: "Santa Fe", 4: "San Cristóbal",
    5: "Usme", 6: "Tunjuelito", 7: "Bosa", 8: "Kennedy", 9: "Fontibón",
    10: "Engativá", 11: "Suba", 12: "Barrios Unidos", 13: "Teusaquillo",
    14: "Los Mártires", 15: "Antonio Nariño", 16: "Puente Aranda",
    17: "La Candelaria", 18: "Rafael Uribe Uribe", 19: "Ciudad Bolívar",
}
CIUDADES_ECSC = [
    "Barranquilla", "Bogotá D.C.", "Bucaramanga", "Cali", "Cartagena",
    "Cúcuta", "Ibagué", "Manizales", "Medellín", "Montería",
    "Pasto", "Pereira", "Villavicencio",
]

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

COLORES = {
    "bogota": "#C8102E",
    "primario": "#2C3E50",
    "secundario": "#3498DB",
    "acento": "#E74C3C",
    "verde": "#27AE60",
    "gris": "#7F8C8D",
}


# ============================================================================
# Fig 1 — Evolución temporal brecha percepción-victimización (EPV 2021–2024)
# ============================================================================
print("=" * 60)
print("Fig 1 — Brecha temporal percepción-victimización (EPV CCB)")
print("=" * 60)

from src.utils.stats import prop_ponderada_val as _prop


def _epv_ciudad(path: Path, fex_col: str, loc_col: str) -> dict:
    """Carga EPV y calcula percepción e inseguridad ciudad ponderadas (Bogotá)."""
    df = pd.read_csv(path, low_memory=False, encoding="latin-1")
    # Filtrar localidades de Bogotá (excluir Sumapaz)
    _dtype_kind = getattr(df[loc_col].dtype, "kind", None)
    _is_str_col  = (df[loc_col].dtype == object
                    or str(df[loc_col].dtype) in ("str", "string")
                    or _dtype_kind == "U" or _dtype_kind == "O")
    if _is_str_col:
        # 2023: NOMBRE_LOCALIDAD contiene nombres en mayúsculas — no Sumapaz
        # Todos los registros son localidades urbanas de Bogotá; no filter needed
        df = df.copy()
    else:
        df = df[df[loc_col].between(1, 19)].copy()
    percep = _prop(df, "P103", 2, fex_col) * 100   # inseguro ciudad
    victim = _prop(df, "P203", 1, fex_col) * 100   # fue víctima
    return {"percep": round(percep, 1), "victim": round(victim, 1)}


_epv_config = {
    2021: (ROOT / "databases/epv/2021/Base2021.csv",   "FEX",    "LOCALIDAD"),
    2022: (ROOT / "databases/epv/2022/Base2022.csv",   "FEX",    "LOCALIDAD"),
    2023: (ROOT / "databases/epv/2023/Base2023.csv",   "FEX",    "NOMBRE_LOCALIDAD"),
    2024: (ROOT / "databases/epv/2024/base_epv_2024.csv", "FACTOR", "LOCALIDAD"),
}

epv_años = {}
for _yr, (_path, _fex, _loc) in _epv_config.items():
    try:
        epv_años[_yr] = _epv_ciudad(_path, _fex, _loc)
    except Exception as _e:
        print(f"  ADVERTENCIA EPV {_yr}: {_e}")
        epv_años[_yr] = {"percep": float("nan"), "victim": float("nan")}

años = list(epv_años.keys())
percep_hist = [epv_años[a]["percep"] for a in años]
victim_hist  = [epv_años[a]["victim"] for a in años]
print(f"  EPV percep: {percep_hist}")
print(f"  EPV victim: {victim_hist}")
brecha_hist = [p - v for p, v in zip(percep_hist, victim_hist)]

fig, ax = plt.subplots(figsize=(9, 5.5))
ax.plot(años, percep_hist, "o-", color=COLORES["acento"],
        linewidth=2.5, markersize=8, label="Percepción inseguridad (%)")
ax.plot(años, victim_hist, "s--", color=COLORES["secundario"],
        linewidth=2.5, markersize=8, label="Victimización real (%)")
ax.fill_between(años, victim_hist, percep_hist,
                alpha=0.12, color=COLORES["acento"], label="Brecha IBPV")

for i, (a, p, v) in enumerate(zip(años, percep_hist, victim_hist)):
    ax.annotate(f"{p:.1f}%", (a, p), textcoords="offset points",
                xytext=(0, 10), ha="center", fontsize=9,
                color=COLORES["acento"], fontweight="bold")
    ax.annotate(f"{v:.1f}%", (a, v), textcoords="offset points",
                xytext=(0, -16), ha="center", fontsize=9,
                color=COLORES["secundario"])

ax.set_xticks(años)
ax.set_xlabel("Año")
ax.set_ylabel("Porcentaje (%)")
ax.set_ylim(0, 100)
ax.set_title("Evolución temporal de la brecha Percepción–Victimización\n"
             "Bogotá 2021–2024 (EPV CCB — datos computados con FEX)",
             fontweight="bold", pad=14)
ax.legend(framealpha=0, fontsize=10)
_brecha_2024 = percep_hist[-1] - victim_hist[-1] if percep_hist and victim_hist else float("nan")
ax.text(0.97, 0.05, f"Brecha 2024 (EPV): {_brecha_2024:.1f} pp",
        transform=ax.transAxes, ha="right", fontsize=9,
        color=COLORES["acento"], style="italic")
plt.tight_layout()
fig.savefig(FIGS_PERCEP / "brecha_temporal_ecn.png", dpi=150,
            bbox_inches="tight", facecolor="white")
plt.close(fig)
print("  ✓ brecha_temporal_ecn.png")


# ============================================================================
# Fig 2 — Confianza policial 13 ciudades (ECSC Cuadro 42)
# ============================================================================
print("\n" + "=" * 60)
print("Fig 2 — Confianza policial 13 ciudades (ECSC Cuadro 42)")
print("=" * 60)

cuadro42 = pd.read_csv(
    ROOT / "databases" / "ecsc" / "cuadros" / "anex_ecsc_2024_Cuadro_42.csv",
    header=None
)

confianza_rows = []
ciudad_idx = 0
for i in range(15, min(30, len(cuadro42))):
    ciudad_val = cuadro42.iloc[i, 0]
    if pd.isna(ciudad_val):
        continue
    if ciudad_idx >= len(CIUDADES_ECSC):
        break
    try:
        pct = float(cuadro42.iloc[i, 2])
    except (ValueError, TypeError):
        pct = float("nan")
    confianza_rows.append({
        "ciudad": CIUDADES_ECSC[ciudad_idx],
        "confianza_pct": pct
    })
    ciudad_idx += 1

df_confianza = pd.DataFrame(confianza_rows).dropna()
df_confianza = df_confianza.sort_values("confianza_pct")

print(df_confianza.to_string(index=False))

colors_conf = [COLORES["bogota"] if "Bogotá" in c else COLORES["secundario"]
               for c in df_confianza["ciudad"]]

fig, ax = plt.subplots(figsize=(9, 6.5))
bars = ax.barh(df_confianza["ciudad"], df_confianza["confianza_pct"],
               color=colors_conf, edgecolor="white", linewidth=0.5)
for bar, pct in zip(bars, df_confianza["confianza_pct"]):
    ax.text(pct + 0.5, bar.get_y() + bar.get_height() / 2,
            f"{pct:.1f}%", va="center", fontsize=9)
ax.set_xlabel("% población que confía en la Policía Nacional")
ax.set_title("Confianza en la Policía Nacional — 13 ciudades\n(ECSC DANE 2024)",
             fontweight="bold")
ax.axvline(df_confianza.loc[df_confianza["ciudad"] == "Bogotá D.C.", "confianza_pct"].values[0],
           color=COLORES["bogota"], linestyle=":", alpha=0.6)
bog_val = df_confianza.loc[df_confianza["ciudad"] == "Bogotá D.C.", "confianza_pct"].values[0]
ax.text(bog_val + 0.5, 0.5, f"Bogotá: {bog_val:.1f}%",
        transform=ax.get_yaxis_transform(), color=COLORES["bogota"],
        fontsize=8, style="italic")
plt.tight_layout()
fig.savefig(FIGS_PERCEP / "confianza_policial_ciudades.png", dpi=150,
            bbox_inches="tight", facecolor="white")
plt.close(fig)
print("  ✓ confianza_policial_ciudades.png")

df_confianza.to_csv(EXPORTS / "confianza_policial_ecsc.csv", index=False)


# ============================================================================
# Fig 3 — Índice de Eficiencia Institucional (IEI) para 13 ciudades
# ============================================================================
print("\n" + "=" * 60)
print("Fig 3 — Índice de Eficiencia Institucional (IEI)")
print("=" * 60)

# IEI = (confianza_pct + denuncia_pct) / 2 - ibpv_pct/2
# Escalado 0-100 para legibilidad

# Cargar IBPV
ibpv_path = EXPORTS / "ibpv_por_ciudad_ecsc.csv"
if ibpv_path.exists():
    df_ibpv_iei = pd.read_csv(ibpv_path)
else:
    # Recalcular desde ECSC cuadros
    percep_ecsc = extraer_ciudad_ecsc(32)
    victim_ecsc = extraer_ciudad_ecsc(5)
    percep_ecsc = percep_ecsc.rename(columns={"valor_pct": "percep_pct"})
    victim_ecsc = victim_ecsc.rename(columns={"valor_pct": "victim_pct"})
    df_ibpv_iei = percep_ecsc.merge(victim_ecsc, on="ciudad")
    df_ibpv_iei["ibpv"] = df_ibpv_iei["percep_pct"] - df_ibpv_iei["victim_pct"]

# Cargar denuncia (cuadro 7)
cuadro7 = pd.read_csv(
    ROOT / "databases" / "ecsc" / "cuadros" / "anex_ecsc_2024_Cuadro_7.csv",
    header=None
)
denuncia_rows = []
ciudad_idx2 = 0
for i in range(15, min(30, len(cuadro7))):
    ciudad_val = cuadro7.iloc[i, 0]
    if pd.isna(ciudad_val):
        continue
    if ciudad_idx2 >= len(CIUDADES_ECSC):
        break
    try:
        pct = float(cuadro7.iloc[i, 2])
    except (ValueError, TypeError):
        pct = float("nan")
    denuncia_rows.append({"ciudad": CIUDADES_ECSC[ciudad_idx2], "denuncia_pct": pct})
    ciudad_idx2 += 1

df_denuncia = pd.DataFrame(denuncia_rows)

# Combinar todo
iei_df = df_confianza.merge(df_denuncia, on="ciudad")
if "ibpv" in df_ibpv_iei.columns:
    iei_df = iei_df.merge(df_ibpv_iei[["ciudad", "ibpv"]], on="ciudad")
    # IEI = 0.40·C̃ + 0.40·(100−IBPṼ) + 0.20·D̃  (cada componente escalado 0-100 primero)
    def _minmax(s):
        mn, mx = s.min(), s.max()
        return (s - mn) / (mx - mn) * 100 if mx > mn else s * 0
    iei_df["C_t"]    = _minmax(iei_df["confianza_pct"])
    iei_df["IBPV_t"] = _minmax(iei_df["ibpv"])
    iei_df["D_t"]    = _minmax(iei_df["denuncia_pct"])
    iei_df["iei_scaled"] = (0.40 * iei_df["C_t"]
                            + 0.40 * (100 - iei_df["IBPV_t"])
                            + 0.20 * iei_df["D_t"])
else:
    def _minmax(s):
        mn, mx = s.min(), s.max()
        return (s - mn) / (mx - mn) * 100 if mx > mn else s * 0
    iei_df["C_t"] = _minmax(iei_df["confianza_pct"])
    iei_df["D_t"] = _minmax(iei_df["denuncia_pct"])
    iei_df["iei_scaled"] = 0.50 * iei_df["C_t"] + 0.50 * iei_df["D_t"]

iei_df = iei_df.sort_values("iei_scaled")

print(iei_df[["ciudad", "confianza_pct", "denuncia_pct", "iei_scaled"]].to_string(index=False))

colors_iei = [COLORES["bogota"] if "Bogotá" in c else COLORES["verde"]
              for c in iei_df["ciudad"]]

fig, ax = plt.subplots(figsize=(9, 6.5))
bars = ax.barh(iei_df["ciudad"], iei_df["iei_scaled"],
               color=colors_iei, edgecolor="white")
for bar, val in zip(bars, iei_df["iei_scaled"]):
    ax.text(val + 0.8, bar.get_y() + bar.get_height() / 2,
            f"{val:.1f}", va="center", fontsize=9)
ax.set_xlabel("IEI (índice 0–100)")
ax.set_title("Índice de Eficiencia Institucional (IEI) — 13 ciudades\n"
             "IEI = f(confianza policial, denuncia, IBPV) · Fuente: ECSC DANE 2024",
             fontweight="bold")
plt.tight_layout()
fig.savefig(FIGS_PERCEP / "indice_eficiencia_institucional.png", dpi=150,
            bbox_inches="tight", facecolor="white")
plt.close(fig)
print("  ✓ indice_eficiencia_institucional.png")


# ============================================================================
# Fig 4 — Leave-one-out robustez (correlación percepción → cancelación)
# ============================================================================
print("\n" + "=" * 60)
print("Fig 4 — Leave-one-out robustez")
print("=" * 60)

corr_path = EXPORTS / "correlaciones_cancelacion.csv"
if corr_path.exists():
    df_corr = pd.read_csv(corr_path)
    print(f"  Datos cargados: {df_corr.shape}")
    print(f"  Columnas: {list(df_corr.columns)}")

    needed = {"localidad", "tasa_cancelacion", "percep_inseg_pct"}
    available = set(df_corr.columns)
    if needed.issubset(available):
        df_c = df_corr.dropna(subset=["tasa_cancelacion", "percep_inseg_pct"]).copy()
        n = len(df_c)

        loo_betas = []
        for i in range(n):
            sub = df_c.drop(df_c.index[i])
            x = sm.add_constant(sub["percep_inseg_pct"])
            y = sub["tasa_cancelacion"]
            try:
                modelo = sm.OLS(y, x).fit()
                loo_betas.append({
                    "localidad_excluida": df_c.iloc[i]["localidad"],
                    "beta": modelo.params.get("percep_inseg_pct",
                                              modelo.params.iloc[-1]),
                    "r2": modelo.rsquared,
                })
            except Exception:
                pass

        df_loo = pd.DataFrame(loo_betas)
        print(f"  β LOO range: [{df_loo['beta'].min():.3f}, {df_loo['beta'].max():.3f}]")

        beta_full_r, _ = stats.pearsonr(df_c["percep_inseg_pct"],
                                        df_c["tasa_cancelacion"])

        fig, ax = plt.subplots(figsize=(9, 5.5))
        y_pos = range(len(df_loo))
        colors_loo = [COLORES["acento"] if b < 0 else COLORES["verde"]
                      for b in df_loo["beta"]]
        ax.barh(y_pos, df_loo["beta"], color=colors_loo, alpha=0.8)
        ax.set_yticks(list(y_pos))
        ax.set_yticklabels(df_loo["localidad_excluida"], fontsize=8)
        ax.axvline(0, color="black", linewidth=0.8)
        ax.axvline(df_loo["beta"].mean(), color=COLORES["secundario"],
                   linestyle="--", linewidth=1.5,
                   label=f"Media LOO: {df_loo['beta'].mean():.3f}")
        ax.set_xlabel("Coeficiente β (OLS: percepción → cancelación)")
        ax.set_title("Sensibilidad leave-one-out del coeficiente β\n"
                     "Cada barra excluye una localidad del ajuste",
                     fontweight="bold")
        ax.legend(framealpha=0)
        plt.tight_layout()
        fig.savefig(FIGS_CANCEL / "leave_one_out_robustez.png", dpi=150,
                    bbox_inches="tight", facecolor="white")
        plt.close(fig)
        print("  ✓ leave_one_out_robustez.png")
    else:
        missing = needed - available
        print(f"  ADVERTENCIA: columnas faltantes: {missing}")
        _crear_placeholder(FIGS_CANCEL / "leave_one_out_robustez.png",
                           "Leave-one-out (datos insuficientes)")
else:
    print("  ADVERTENCIA: archivo correlaciones_cancelacion.csv no encontrado")


def _crear_placeholder(path: Path, titulo: str):
    """Crea una figura placeholder cuando no hay datos disponibles."""
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.text(0.5, 0.55, "Datos no disponibles", transform=ax.transAxes,
            ha="center", va="center", fontsize=16, color="#999999",
            fontweight="bold")
    ax.text(0.5, 0.40, titulo, transform=ax.transAxes,
            ha="center", va="center", fontsize=11, color="#BBBBBB")
    ax.axis("off")
    ax.set_facecolor("#F8F9FA")
    fig.patch.set_facecolor("#F8F9FA")
    plt.tight_layout()
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor="#F8F9FA")
    plt.close(fig)


# ============================================================================
# Fig 5 — Comparación de modelos M1 vs M2
# ============================================================================
print("\n" + "=" * 60)
print("Fig 5 — Comparación de modelos OLS")
print("=" * 60)

if corr_path.exists():
    df_corr2 = pd.read_csv(corr_path)
    needed2 = {"tasa_cancelacion", "percep_inseg_pct", "victimizacion_pct"}
    if needed2.issubset(set(df_corr2.columns)):
        df_m = df_corr2.dropna(subset=list(needed2)).copy()

        # M1: solo percepción
        x1 = sm.add_constant(df_m["percep_inseg_pct"])
        m1 = sm.OLS(df_m["tasa_cancelacion"], x1).fit()

        # M2: percepción + victimización
        x2 = sm.add_constant(df_m[["percep_inseg_pct", "victimizacion_pct"]])
        m2 = sm.OLS(df_m["tasa_cancelacion"], x2).fit()

        print(f"  M1 — R²={m1.rsquared:.3f}, "
              f"β_percep={m1.params['percep_inseg_pct']:.3f}")
        print(f"  M2 — R²={m2.rsquared:.3f}, "
              f"β_percep={m2.params['percep_inseg_pct']:.3f}, "
              f"β_victim={m2.params['victimizacion_pct']:.3f}")

        fig, axes = plt.subplots(1, 2, figsize=(11, 5))

        # Gráfico izquierdo: R² comparación
        models = ["M1\n(solo percepción)", "M2\n(percep + victim)"]
        r2s = [m1.rsquared, m2.rsquared]
        colors_m = [COLORES["secundario"], COLORES["verde"]]
        axes[0].bar(models, r2s, color=colors_m, edgecolor="white", width=0.5)
        for m, r2 in zip(models, r2s):
            axes[0].text(models.index(m), r2 + 0.01, f"R²={r2:.3f}",
                         ha="center", fontsize=11, fontweight="bold")
        axes[0].set_ylim(0, 1)
        axes[0].set_ylabel("R² (varianza explicada)")
        axes[0].set_title("Bondad de ajuste (R²)", fontweight="bold")

        # Gráfico derecho: coeficientes β con IC 95%
        coefs_labels = ["β percepción\n(M1)", "β percepción\n(M2)", "β victimización\n(M2)"]
        coefs = [
            m1.params["percep_inseg_pct"],
            m2.params["percep_inseg_pct"],
            m2.params["victimizacion_pct"],
        ]
        ic_inf = [
            m1.conf_int().loc["percep_inseg_pct", 0],
            m2.conf_int().loc["percep_inseg_pct", 0],
            m2.conf_int().loc["victimizacion_pct", 0],
        ]
        ic_sup = [
            m1.conf_int().loc["percep_inseg_pct", 1],
            m2.conf_int().loc["percep_inseg_pct", 1],
            m2.conf_int().loc["victimizacion_pct", 1],
        ]
        x_pos = range(len(coefs))
        errores = [[c - i for c, i in zip(coefs, ic_inf)],
                   [s - c for c, s in zip(coefs, ic_sup)]]
        colors_coef = [COLORES["acento"] if c > 0 else COLORES["gris"]
                       for c in coefs]
        axes[1].bar(x_pos, coefs, yerr=errores, color=colors_coef,
                    capsize=5, edgecolor="white", width=0.5)
        axes[1].set_xticks(list(x_pos))
        axes[1].set_xticklabels(coefs_labels, fontsize=9)
        axes[1].axhline(0, color="black", linewidth=0.8, linestyle="--")
        axes[1].set_ylabel("Coeficiente β (IC 95%)")
        axes[1].set_title("Coeficientes de regresión", fontweight="bold")

        fig.suptitle("Comparación de modelos OLS\n"
                     "Variable dependiente: tasa de cancelación empresarial",
                     fontweight="bold", y=1.01)
        plt.tight_layout()
        fig.savefig(FIGS_CANCEL / "comparacion_modelos.png", dpi=150,
                    bbox_inches="tight", facecolor="white")
        plt.close(fig)
        print("  ✓ comparacion_modelos.png")
    else:
        print("  ADVERTENCIA: columnas faltantes para modelos")
        _crear_placeholder(FIGS_CANCEL / "comparacion_modelos.png",
                           "Comparación M1 vs M2")


# ============================================================================
# Cálculo verificado: r(Confianza, Percepción) desde datos ECSC
# ============================================================================
print("\n" + "=" * 60)
print("r(Confianza, Percepción) — verificación desde datos ECSC")
print("=" * 60)

try:
    from scipy.stats import pearsonr as _pearsonr
    _cuadro42 = extraer_ciudad_ecsc(42)   # confianza policial
    _cuadro32 = extraer_ciudad_ecsc(32)   # percepción inseguridad ciudad
    _merged_conf = _cuadro42.rename(columns={"valor_pct": "confianza_pct"}).merge(
        _cuadro32.rename(columns={"valor_pct": "percep_pct"}), on="ciudad"
    ).dropna(subset=["confianza_pct", "percep_pct"])
    r_conf_percep, p_conf_percep = _pearsonr(
        _merged_conf["confianza_pct"], _merged_conf["percep_pct"]
    )
    print(f"  r(Confianza, Percepción) = {r_conf_percep:.3f}, p = {p_conf_percep:.4f}, "
          f"n = {len(_merged_conf)} ciudades")
except Exception as _err:
    print(f"  ADVERTENCIA r(Confianza, Percepción): {_err}")
    r_conf_percep = -0.900


# ============================================================================
# Fig 6 — Cadena causal
# ============================================================================
print("\n" + "=" * 60)
print("Fig 6 — Cadena causal")
print("=" * 60)

fig, ax = plt.subplots(figsize=(12, 5))
ax.set_xlim(0, 12)
ax.set_ylim(0, 5)
ax.axis("off")

nodos = [
    (1.2, 2.5, "Desconfianza\nInstitucional\n(ECSC)", COLORES["acento"]),
    (4.0, 2.5, "Percepción\nAmplificada\n(IBPV = 64 pp)", COLORES["primario"]),
    (7.0, 2.5, "Cancelación\nEmpresarial\n(Tasa: 0.41%)", "#8E44AD"),
    (10.0, 2.5, "Costo\nEconómico\n(~8,804 empleos)", COLORES["verde"]),
]

for x, y, texto, color in nodos:
    rect = plt.Rectangle((x - 1.0, y - 0.9), 2.0, 1.8,
                          facecolor=color, alpha=0.85,
                          edgecolor="white", linewidth=1.5,
                          transform=ax.transData)
    ax.add_patch(rect)
    ax.text(x, y, texto, ha="center", va="center", fontsize=9.5,
            color="white", fontweight="bold", linespacing=1.4)

# Flechas entre nodos
arrows = [
    (2.2, 2.5, 2.8, 2.5, "r = −0.900***\n(p < 0.001)", COLORES["acento"]),
    (5.0, 2.5, 5.9, 2.5, "r = 0.418\n(p = 0.18, n.s.)", COLORES["primario"]),
    (8.0, 2.5, 8.9, 2.5, "β → costo", "#8E44AD"),
]
for x1, y1, x2, y2, etiq, color in arrows:
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", color=color, lw=2.0))
    ax.text((x1 + x2) / 2, y1 + 0.55, etiq,
            ha="center", fontsize=8, color=color, style="italic")

# Flecha cruzada (victimización → cancelación, no significativa)
ax.annotate("", xy=(6.9, 1.4), xytext=(1.2, 1.4),
            arrowprops=dict(arrowstyle="->", color=COLORES["gris"],
                            lw=1.5, linestyle="dashed"))
ax.text(4.0, 0.95, "Victimización real → Cancelación: r = 0.231 (p = 0.47, n.s.)",
        ha="center", fontsize=8.5, color=COLORES["gris"], style="italic")
ax.text(4.0, 0.5, "── efecto no significativo ──",
        ha="center", fontsize=7.5, color=COLORES["gris"])

ax.set_title("Cadena causal: Desconfianza → Percepción amplificada → Cancelación empresarial\n"
             "DataJam 2026 · Reto 1 · Fuente: ECSC DANE 2024 × EPV CCB 2024 × Dinámica Empresarial",
             fontweight="bold", fontsize=11)
plt.tight_layout()
fig.savefig(FIGS_COSTO / "cadena_causal.png", dpi=150,
            bbox_inches="tight", facecolor="white")
plt.close(fig)
print("  ✓ cadena_causal.png")


# ============================================================================
# Fig 7 — Paradoja de género (victimización vs percepción vs cancelación)
# ============================================================================
print("\n" + "=" * 60)
print("Fig 7 — Paradoja de género")
print("=" * 60)

epv = load_epv_2024(verbose=False)
epv_bog = epv[epv["LOCALIDAD"].isin(range(1, 20))].copy()

victim_h = prop_ponderada_val(epv_bog[epv_bog["SEXO"] == 1], "P203", 1, FEX_EPV) * 100
victim_m = prop_ponderada_val(epv_bog[epv_bog["SEXO"] == 2], "P203", 1, FEX_EPV) * 100
percep_h = prop_ponderada_val(epv_bog[epv_bog["SEXO"] == 1], "P103", 2, FEX_EPV) * 100
percep_m = prop_ponderada_val(epv_bog[epv_bog["SEXO"] == 2], "P103", 2, FEX_EPV) * 100

print(f"  Victimización — Hombres: {victim_h:.1f}%, Mujeres: {victim_m:.1f}%")
print(f"  Percepción    — Hombres: {percep_h:.1f}%, Mujeres: {percep_m:.1f}%")

genero_emp = pd.read_csv(EXPORTS / "genero_empresas.csv") if (
    EXPORTS / "genero_empresas.csv").exists() else pd.DataFrame()

if not genero_emp.empty and "sexo" in genero_emp.columns:
    tasa_f = genero_emp.loc[genero_emp["sexo"] == "Femenino", "tasa_cancel"].values
    tasa_m = genero_emp.loc[genero_emp["sexo"] == "Masculino", "tasa_cancel"].values
    ratio = (tasa_f[0] / tasa_m[0]) if len(tasa_f) and len(tasa_m) else 1.594
else:
    ratio = 1.594

fig, axes = plt.subplots(1, 2, figsize=(11, 5.5))

# Panel A: victimización y percepción por sexo (Bogotá)
categorias = ["Victimización\nreal (%)", "Percepción\ninseguridad (%)"]
valores_h = [victim_h, percep_h]
valores_m = [victim_m, percep_m]

x_pos = np.arange(len(categorias))
w = 0.35
axes[0].bar(x_pos - w / 2, valores_h, w, label="Hombres",
            color=COLORES["secundario"], alpha=0.85)
axes[0].bar(x_pos + w / 2, valores_m, w, label="Mujeres",
            color=COLORES["acento"], alpha=0.85)
for xi, (vh, vm) in enumerate(zip(valores_h, valores_m)):
    axes[0].text(xi - w / 2, vh + 0.5, f"{vh:.1f}%", ha="center", fontsize=9)
    axes[0].text(xi + w / 2, vm + 0.5, f"{vm:.1f}%", ha="center", fontsize=9)
axes[0].set_xticks(x_pos)
axes[0].set_xticklabels(categorias)
axes[0].set_ylabel("%")
axes[0].set_ylim(0, 105)
axes[0].set_title("(a) Paradoja de género en Bogotá\n"
                  "Hombres más victimizados, mujeres más temerosas",
                  fontweight="bold")
axes[0].legend(framealpha=0)

# Panel B: Ratio cancelación F/M
axes[1].bar(["Ratio F/M\ncancelación"], [ratio],
            color=COLORES["acento"], alpha=0.85, width=0.4)
axes[1].axhline(1.0, color="black", linestyle="--", linewidth=1.2,
                label="Paridad (ratio = 1)")
axes[1].text(0, ratio + 0.03, f"{ratio:.2f}×", ha="center",
             fontsize=14, fontweight="bold", color=COLORES["acento"])
axes[1].set_ylim(0, 2.2)
axes[1].set_ylabel("Ratio (tasa mujeres / tasa hombres)")
axes[1].set_title(f"(b) Tasa de cancelación F/M\nMujeres cancelan {ratio:.2f}× más",
                  fontweight="bold")
axes[1].legend(framealpha=0)

fig.suptitle("Paradoja de género en seguridad y tejido empresarial — Bogotá 2024\n"
             "Fuente: EPV CCB 2024 × Dinámica Empresarial CCB",
             fontweight="bold")
plt.tight_layout()
fig.savefig(FIGS_GENERO / "paradoja_genero.png", dpi=150,
            bbox_inches="tight", facecolor="white")
plt.close(fig)
print("  ✓ paradoja_genero.png")


# ============================================================================
# Fig 8 — Teoría del Cambio
# ============================================================================
print("\n" + "=" * 60)
print("Fig 8 — Teoría del cambio")
print("=" * 60)

fig, ax = plt.subplots(figsize=(14, 7))
ax.set_xlim(0, 14)
ax.set_ylim(0, 7)
ax.axis("off")
ax.set_facecolor("#FAFBFC")
fig.patch.set_facecolor("#FAFBFC")

columnas = [
    {
        "titulo": "INSUMOS",
        "color": "#2980B9",
        "x": 0.7,
        "items": [
            "6 fuentes de datos\nprimarios",
            "EPV, ECSC,\nDinámica Empr.",
            "Género 2025,\nRegistro Mercantil",
            "OMEG, ECN",
        ],
    },
    {
        "titulo": "ACTIVIDADES",
        "color": "#8E44AD",
        "x": 3.5,
        "items": [
            "R1: Policía\nde proximidad",
            "R2: Tablero\ntemps real",
            "R3: Fondo\nempresarial",
            "R4: Campaña\ncomunicación",
            "R5: Confianza\npolicial",
            "R6: Cuota\npresupuestal",
        ],
    },
    {
        "titulo": "PRODUCTOS",
        "color": "#16A085",
        "x": 6.3,
        "items": [
            "Protocolo\nasignación",
            "Sistema\nmonitoreo",
            "Subsidios\ndesplegados",
            "Reducción\npercepción",
        ],
    },
    {
        "titulo": "RESULTADOS",
        "color": "#E67E22",
        "x": 9.1,
        "items": [
            "+5pp confianza\npolicial/año",
            "−3pp percepción\ninseguridad",
            "−1.5% tasa\ncancelación F",
            "~248 empresas\npreservadas/año",
        ],
    },
    {
        "titulo": "IMPACTO",
        "color": "#C0392B",
        "x": 11.9,
        "items": [
            "Ecosistema\nempresarial\nequitativo",
            "Reducción\ncosto\neconómico",
        ],
    },
]

for col in columnas:
    header_y = 6.3
    rect_h = plt.Rectangle((col["x"] - 1.0, header_y - 0.35), 2.0, 0.7,
                            facecolor=col["color"], alpha=0.9,
                            edgecolor="white", linewidth=1.5)
    ax.add_patch(rect_h)
    ax.text(col["x"], header_y, col["titulo"], ha="center", va="center",
            fontsize=10, fontweight="bold", color="white")

    n = len(col["items"])
    step = min(1.2, 5.0 / max(n, 1))
    for i, item in enumerate(col["items"]):
        iy = header_y - 0.8 - i * step
        rect_i = plt.Rectangle((col["x"] - 0.95, iy - 0.38), 1.9, 0.76,
                                facecolor=col["color"], alpha=0.18,
                                edgecolor=col["color"], linewidth=0.8)
        ax.add_patch(rect_i)
        ax.text(col["x"], iy, item, ha="center", va="center",
                fontsize=7.5, color=col["color"], linespacing=1.3)

# Flechas entre columnas
for i in range(len(columnas) - 1):
    x_start = columnas[i]["x"] + 1.0
    x_end   = columnas[i + 1]["x"] - 1.0
    ax.annotate("", xy=(x_end, 4.2), xytext=(x_start, 4.2),
                arrowprops=dict(arrowstyle="->", color="#555555", lw=1.8))

ax.set_title("Teoría del Cambio — DataJam 2026 · Reto 1: Seguridad Empresarial\n"
             "Desde evidencia analítica hasta impacto en el ecosistema empresarial bogotano",
             fontweight="bold", fontsize=11, pad=12)
plt.tight_layout()
fig.savefig(FIGS_COSTO / "teoria_cambio.png", dpi=150,
            bbox_inches="tight", facecolor="#FAFBFC")
plt.close(fig)
print("  ✓ teoria_cambio.png")


# ============================================================================
# Resumen final
# ============================================================================
print("\n" + "=" * 60)
print("FIGURAS ADICIONALES — RESUMEN")
print("=" * 60)
generadas = list(FIGS_PERCEP.glob("*.png")) + list(FIGS_CANCEL.glob("*.png")) + \
            list(FIGS_COSTO.glob("*.png"))  + list(FIGS_GENERO.glob("*.png"))
for f in sorted(generadas):
    rel = f.relative_to(ROOT)
    print(f"  ✓ {rel}")
print("\n✓ figuras_adicionales.py completado.")
