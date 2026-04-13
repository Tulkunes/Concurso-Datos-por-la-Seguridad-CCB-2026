"""
Funciones estadísticas con soporte de ponderación (FEX).
DataJam 2026 — Reto 1: Seguridad Empresarial

REGLA CRÍTICA: SIEMPRE usar FEX para proporciones poblacionales.
  correcto = sum(df[condicion][fex_col]) / sum(df[fex_col])
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats


def prop_ponderada(df: pd.DataFrame, condicion_mask: pd.Series, fex_col: str) -> float:
    """
    Proporción poblacional ponderada con FEX.

    Parámetros:
      df           : DataFrame con la población completa
      condicion_mask: máscara booleana del numerador
      fex_col      : nombre de la columna FEX en df

    Retorna fracción [0, 1].
    """
    df_clean = df.dropna(subset=[fex_col])
    condicion_clean = condicion_mask.reindex(df_clean.index).fillna(False)
    total_fex = df_clean[fex_col].astype(float).sum()
    if total_fex == 0:
        return float("nan")
    num_fex = df_clean.loc[condicion_clean, fex_col].astype(float).sum()
    return float(num_fex / total_fex)


def prop_ponderada_val(
    df: pd.DataFrame, col: str, valor, fex_col: str,
    dropna_col: bool = True
) -> float:
    """
    Proporción ponderada para df[col] == valor.

    Conveniente envoltura de prop_ponderada.
    """
    if col not in df.columns:
        return float("nan")
    sub = df.dropna(subset=[col]) if dropna_col else df
    mask = sub[col] == valor
    return prop_ponderada(sub, mask, fex_col)


def media_ponderada(df: pd.DataFrame, col: str, fex_col: str) -> float:
    """Media ponderada de col usando FEX."""
    sub = df.dropna(subset=[col, fex_col])
    w = sub[fex_col].astype(float)
    v = sub[col].astype(float)
    if w.sum() == 0:
        return float("nan")
    return float(np.average(v, weights=w))


def pearson_ic(x: pd.Series, y: pd.Series) -> dict:
    """
    Correlación de Pearson con p-valor e IC 95% bootstrap.

    Retorna dict con: r, p, ic_inf, ic_sup, n.
    """
    # Alinear y limpiar
    df_tmp = pd.DataFrame({"x": x, "y": y}).dropna()
    n = len(df_tmp)
    if n < 4:
        return {"r": float("nan"), "p": float("nan"), "ic_inf": float("nan"),
                "ic_sup": float("nan"), "n": n}
    r, p = stats.pearsonr(df_tmp["x"], df_tmp["y"])

    # Bootstrap IC 95%
    np.random.seed(2026)
    n_boot = 2000
    boot_r = np.zeros(n_boot)
    arr_x, arr_y = df_tmp["x"].values, df_tmp["y"].values
    for i in range(n_boot):
        idx = np.random.choice(n, n, replace=True)
        if arr_x[idx].std() > 0 and arr_y[idx].std() > 0:
            boot_r[i] = np.corrcoef(arr_x[idx], arr_y[idx])[0, 1]
        else:
            boot_r[i] = np.nan
    ci = np.nanpercentile(boot_r, [2.5, 97.5])
    return {"r": float(r), "p": float(p), "ic_inf": float(ci[0]),
            "ic_sup": float(ci[1]), "n": int(n)}


def ratio_tasas(
    num_a: float, den_a: float, num_b: float, den_b: float
) -> float:
    """
    Ratio de tasas: (num_a/den_a) / (num_b/den_b).

    Ejemplo: tasa cancelación mujeres / tasa cancelación hombres.
    """
    if den_a == 0 or den_b == 0:
        return float("nan")
    tasa_a = num_a / den_a
    tasa_b = num_b / den_b
    if tasa_b == 0:
        return float("nan")
    return float(tasa_a / tasa_b)
