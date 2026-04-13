"""
modelos_avanzados.py — Modelos de regresión avanzados y análisis espacial.
DataJam 2026 — Reto 1: Seguridad Empresarial

Implementa:
  A. WLS (percepción → cancelación, ponderado por n_encuestados)
  B. Regresión logística binaria (cancelación alta/baja)
  C. Mediación Baron-Kenny (confianza → percepción → cancelación)
  D. Moran's I para agrupamiento espacial del IRET
  E. Correlación VBG × IRET desde datos OMEG
  F. Correlaciones SIEDCO × cancelación empresarial

Genera:
  outputs/data_exports/wls_regression.csv
  outputs/data_exports/logistic_regression.csv
  outputs/data_exports/baron_kenny_mediacion.csv
  outputs/data_exports/morans_i_iret.csv
  outputs/data_exports/vbg_iret_correlacion.csv
  outputs/data_exports/siedco_cancelacion_correlaciones.csv
"""

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

ROOT = Path(__file__).parent.parent.parent
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm

EXPORTS = ROOT / "outputs" / "data_exports"
EXPORTS.mkdir(parents=True, exist_ok=True)

# ─────────────────────────────────────────────
# Cargar datos base
# ─────────────────────────────────────────────
cancel_df = pd.read_csv(EXPORTS / "correlaciones_cancelacion.csv")
iret_df = pd.read_csv(EXPORTS / "iret_por_localidad_2024.csv")

# Merge cancelación + IRET (join por loc_id = localidad_id)
df = cancel_df.merge(
    iret_df[["localidad_id", "n_encuestados", "iret"]],
    left_on="loc_id",
    right_on="localidad_id",
    how="inner"
)
print(f"Localidades en merge base: {len(df)}")

# ─────────────────────────────────────────────
# A. WLS: percepción → cancelación
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("=== A. WLS Regression: Percepción → Cancelación ===")
print("=" * 60)

X_wls = sm.add_constant(df["percep_inseg_pct"])
wls_model = sm.WLS(df["tasa_cancelacion"], X_wls, weights=df["n_encuestados"]).fit()
wls_beta  = wls_model.params["percep_inseg_pct"]
wls_se    = wls_model.bse["percep_inseg_pct"]
wls_p     = wls_model.pvalues["percep_inseg_pct"]
wls_r2    = wls_model.rsquared

print(f"β = {wls_beta:.4f}, SE = {wls_se:.4f}, p = {wls_p:.4f}, R² = {wls_r2:.4f}")

pd.DataFrame([{
    "modelo": "WLS_percepcion_cancelacion",
    "beta": wls_beta, "se": wls_se, "p": wls_p, "r2": wls_r2,
    "n": len(df)
}]).to_csv(EXPORTS / "wls_regression.csv", index=False)
print("  ✓ wls_regression.csv")

# ─────────────────────────────────────────────
# B. Regresión logística binaria
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("=== B. Logistic Regression (Cancelación alta/baja) ===")
print("=" * 60)

mediana = df["tasa_cancelacion"].median()
df["cancel_alta"] = (df["tasa_cancelacion"] > mediana).astype(int)

X_log = sm.add_constant(df[["percep_inseg_pct", "victimizacion_pct"]])
logit_model = sm.Logit(df["cancel_alta"], X_log).fit(disp=0)

or_percep   = np.exp(logit_model.params["percep_inseg_pct"])
ci_lo       = np.exp(logit_model.conf_int().loc["percep_inseg_pct", 0])
ci_hi       = np.exp(logit_model.conf_int().loc["percep_inseg_pct", 1])
p_percep    = logit_model.pvalues["percep_inseg_pct"]
aic_logit   = logit_model.aic

print(f"OR(percepción) = {or_percep:.3f}, IC 95%: [{ci_lo:.3f}, {ci_hi:.3f}]")
print(f"p = {p_percep:.4f}, AIC = {aic_logit:.1f}")

pd.DataFrame([{
    "modelo": "Logit_cancelacion_alta",
    "OR_percepcion": or_percep,
    "IC95_lo": ci_lo, "IC95_hi": ci_hi,
    "p_percepcion": p_percep, "AIC": aic_logit,
    "n": len(df)
}]).to_csv(EXPORTS / "logistic_regression.csv", index=False)
print("  ✓ logistic_regression.csv")

# ─────────────────────────────────────────────
# C. Mediación Baron-Kenny
#    confianza_policia_pct → percep_inseg_pct → tasa_cancelacion
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("=== C. Baron-Kenny Mediation ===")
print("    Confianza → Percepción → Cancelación")
print("=" * 60)

# Path a: confianza → percepción
Xa = sm.add_constant(df["confianza_policia_pct"])
path_a = sm.OLS(df["percep_inseg_pct"], Xa).fit()
a_coef = path_a.params["confianza_policia_pct"]
a_p    = path_a.pvalues["confianza_policia_pct"]

# Path b: percepción → cancelación (ya tenemos r_pc; recalcular OLS)
Xb = sm.add_constant(df["percep_inseg_pct"])
path_b = sm.OLS(df["tasa_cancelacion"], Xb).fit()
b_coef = path_b.params["percep_inseg_pct"]
b_p    = path_b.pvalues["percep_inseg_pct"]

# Path c': confianza → cancelación, controlando percepción
Xc = sm.add_constant(df[["confianza_policia_pct", "percep_inseg_pct"]])
path_c = sm.OLS(df["tasa_cancelacion"], Xc).fit()
c_coef = path_c.params["confianza_policia_pct"]
c_p    = path_c.pvalues["confianza_policia_pct"]

indirect = a_coef * b_coef

print(f"Path a (Confianza→Percepción):              β_a = {a_coef:.4f}, p = {a_p:.4f}")
print(f"Path b (Percepción→Cancelación):            β_b = {b_coef:.4f}, p = {b_p:.4f}")
print(f"Path c' (Confianza→Cancelación|Percepción): β_c = {c_coef:.4f}, p = {c_p:.4f}")
print(f"Efecto indirecto a×b = {indirect:.6f}")

pd.DataFrame([{
    "path_a_beta": a_coef, "path_a_p": a_p,
    "path_b_beta": b_coef, "path_b_p": b_p,
    "path_c_beta": c_coef, "path_c_p": c_p,
    "efecto_indirecto": indirect
}]).to_csv(EXPORTS / "baron_kenny_mediacion.csv", index=False)
print("  ✓ baron_kenny_mediacion.csv")

# ─────────────────────────────────────────────
# D. Moran's I — agrupamiento espacial IRET
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("=== D. Moran's I (IRET — 19 localidades) ===")
print("=" * 60)

try:
    import geopandas as gpd
    from libpysal.weights import Queen
    from esda.moran import Moran

    gdf = gpd.read_file(ROOT / "databases" / "geodata" / "localidades_bogota.geojson")
    gdf["LocCodigo_int"] = gdf["LocCodigo"].astype(int)
    gdf = gdf.merge(
        iret_df[["localidad_id", "iret"]],
        left_on="LocCodigo_int", right_on="localidad_id",
        how="inner"
    )
    gdf = gdf[~gdf.geometry.is_empty].copy()

    w = Queen.from_dataframe(gdf, silence_warnings=True)
    w.transform = "R"

    moran = Moran(gdf["iret"].values, w, permutations=999)
    moran_I   = moran.I
    moran_p   = moran.p_sim
    moran_z   = moran.z_norm

    print(f"I = {moran_I:.4f}, p = {moran_p:.4f} (999 permutaciones), z = {moran_z:.4f}")

    pd.DataFrame([{
        "I_Moran": moran_I, "p_sim": moran_p,
        "z_norm": moran_z, "n_localidades": len(gdf)
    }]).to_csv(EXPORTS / "morans_i_iret.csv", index=False)
    print("  ✓ morans_i_iret.csv")

except Exception as e:
    print(f"  ⚠️  Moran's I falló: {e}")
    moran_I, moran_p = float("nan"), float("nan")

# ─────────────────────────────────────────────
# E. VBG × IRET desde datos OMEG
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("=== E. Correlación VBG × IRET ===")
print("=" * 60)

omeg = pd.read_csv(ROOT / "databases" / "omeg" / "omeg_siedco_delitos_mujer.csv")
# Extraer código numérico de localidad desde "10-Engativá"
omeg["loc_id"] = omeg["Localidad"].str.extract(r"^(\d+)").astype(float)
omeg = omeg[omeg["loc_id"].between(1, 19)]

# Agregar total VBG por localidad (todos los años/meses/hechos)
vbg_loc = omeg.groupby("loc_id")["Casos"].sum().reset_index()
vbg_loc.columns = ["localidad_id", "vbg_total"]

vbg_merge = iret_df.merge(vbg_loc, on="localidad_id", how="inner")
print(f"Localidades con datos VBG: {len(vbg_merge)}")

if len(vbg_merge) >= 4:
    r_vbg, p_vbg = stats.pearsonr(vbg_merge["vbg_total"], vbg_merge["iret"])
    print(f"r(VBG total, IRET) = {r_vbg:.4f}, p = {p_vbg:.4f}, n = {len(vbg_merge)}")
    pd.DataFrame([{
        "r_vbg_iret": r_vbg, "p": p_vbg, "n": len(vbg_merge)
    }]).to_csv(EXPORTS / "vbg_iret_correlacion.csv", index=False)
    print("  ✓ vbg_iret_correlacion.csv")
else:
    print("  ⚠️  Datos insuficientes para r(VBG, IRET)")
    r_vbg, p_vbg = float("nan"), float("nan")

# ─────────────────────────────────────────────
# F. SIEDCO × cancelación empresarial
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("=== F. SIEDCO × Cancelación empresarial ===")
print("=" * 60)

siedco = pd.read_csv(
    ROOT / "databases" / "siedco" / "delito_alto_impacto_localidad_2018_2026.csv"
)

# Usar sólo una fila por localidad (tomar la primera — datos por mes, sumar)
delitos_cols = {
    "hurto_residencias": "Total Hurto Residencias 2024",
    "hurto_comercio":    "Total Hurto Comercio 2024",
    "lesiones_pers":     "Total Lesiones Personales 2024",
    "vif":               "Total Violencia intrafamiliar 2024",
    "hurto_personas":    "Total Hurto Personas 2024",
}

# Agregar por localidad (suma de todos los meses disponibles)
agg_cols = ["Nombre Localidad"] + list(delitos_cols.values())
siedco_agg = (
    siedco[agg_cols]
    .groupby("Nombre Localidad")
    .sum()
    .reset_index()
    .rename(columns={"Nombre Localidad": "localidad"})
)

# Merge con cancelación
# Normalizar nombres (mismos que en correlaciones_cancelacion)
cancel_join = cancel_df[["localidad", "tasa_cancelacion"]].copy()
siedco_merge = cancel_join.merge(siedco_agg, on="localidad", how="inner")
print(f"Localidades en merge SIEDCO: {len(siedco_merge)}")

resultados_siedco = []
for alias, col in delitos_cols.items():
    if col not in siedco_merge.columns:
        continue
    valid = siedco_merge[[col, "tasa_cancelacion"]].dropna()
    if len(valid) < 4:
        continue
    r_s, p_s = stats.pearsonr(valid[col], valid["tasa_cancelacion"])
    print(f"r({alias}, Cancelación) = {r_s:.4f}, p = {p_s:.4f}, n = {len(valid)}")
    resultados_siedco.append({
        "delito": alias, "columna_siedco": col,
        "r": r_s, "p": p_s, "n": len(valid)
    })

if resultados_siedco:
    pd.DataFrame(resultados_siedco).to_csv(
        EXPORTS / "siedco_cancelacion_correlaciones.csv", index=False
    )
    print("  ✓ siedco_cancelacion_correlaciones.csv")

# ─────────────────────────────────────────────
# Resumen
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("=== MODELOS AVANZADOS — RESUMEN ===")
print("=" * 60)
print(f"  WLS β={wls_beta:.4f} p={wls_p:.4f} R²={wls_r2:.4f}")
print(f"  Logit OR={or_percep:.3f} p={p_percep:.4f} AIC={aic_logit:.1f}")
print(f"  Baron-Kenny: a×b={indirect:.6f}")
print(f"  Moran I={moran_I:.4f} p={moran_p:.4f}")
print(f"  VBG×IRET r={r_vbg:.4f} p={p_vbg:.4f}")
print("\n✓ modelos_avanzados.py completado.")
