"""
Cargadores de datos con soporte FEX (Factor de Expansión).
DataJam 2026 — Reto 1: Seguridad Empresarial

Todas las funciones retornan DataFrames con:
- Columnas normalizadas
- Reporte de forma, tipos y % faltantes
- FEX identificado e intacto
"""

from __future__ import annotations

import glob
import unicodedata
import warnings
from pathlib import Path
from typing import Optional

import pandas as pd

from .schema import (
    EPV_2024_PATH,
    GENERO_PATH,
    ECN_2024_PATH,
    DINAMICA_PATH,
    RM_CHUNKS_DIR,
    OMEG_LP_PATH,
    OMEG_FEM_PATH,
    OMEG_SIED_PATH,
    ECSC_CUADROS,
    CIUDADES_ECSC,
)

warnings.filterwarnings("ignore", category=pd.errors.DtypeWarning)
warnings.filterwarnings("ignore", category=pd.errors.ParserWarning)


# ============================================================================
# UTILIDADES INTERNAS
# ============================================================================

def _norm_col(name: str) -> str:
    """Normaliza nombre de columna: minúsculas, sin tildes, guiones→guion bajo."""
    nfkd = unicodedata.normalize("NFKD", str(name))
    ascii_str = "".join(c for c in nfkd if not unicodedata.combining(c))
    return (
        ascii_str.lower()
        .strip()
        .replace(" ", "_")
        .replace("-", "_")
        .replace(".", "_")
        .replace("(", "")
        .replace(")", "")
        .replace("?", "")
        .replace("/", "_")
        .replace("\\", "_")
        .replace(",", "")
    )


def normalizar_columnas(df: pd.DataFrame) -> pd.DataFrame:
    """Normaliza todos los nombres de columnas del DataFrame."""
    df = df.copy()
    df.columns = [_norm_col(c) for c in df.columns]
    return df


def _try_read_csv(path: Path, **kwargs) -> pd.DataFrame:
    """Intenta leer CSV probando encodings comunes."""
    for enc in ["utf-8", "utf-8-sig", "latin-1", "cp1252", "iso-8859-1"]:
        try:
            return pd.read_csv(path, encoding=enc, **kwargs)
        except (UnicodeDecodeError, UnicodeError):
            continue
    raise ValueError(
        f"No se pudo leer {path} con ningún encoding conocido "
        f"[intentados: utf-8, utf-8-sig, latin-1, cp1252, iso-8859-1]"
    )


def _info(df: pd.DataFrame, nombre: str) -> None:
    """Imprime resumen rápido del DataFrame cargado."""
    pct_miss = (df.isnull().mean() * 100).round(1)
    cols_con_nulos = pct_miss[pct_miss > 0]
    print(f"  [{nombre}] shape={df.shape}, "
          f"nulos significativos (>5%): {len(cols_con_nulos[cols_con_nulos > 5])}")


# ============================================================================
# CARGADORES PRINCIPALES
# ============================================================================

def load_epv_2024(verbose: bool = True) -> pd.DataFrame:
    """
    Carga la EPV 2024 (Encuesta de Percepción y Victimización, CCB Bogotá).

    FEX: columna 'FACTOR' (conservada en mayúsculas en el CSV original).
    Columnas clave (mayúsculas originales):
      LOCALIDAD, SEXO, FACTOR, P102, P103, P203, P121, P417, P421
    """
    df = _try_read_csv(EPV_2024_PATH, low_memory=False)
    if verbose:
        _info(df, "EPV-2024")
        print(f"    FEX='FACTOR', valores: {df['FACTOR'].describe()[['min','mean','max']].to_dict()}")
    return df


def load_genero_2025(verbose: bool = True) -> pd.DataFrame:
    """
    Carga la Encuesta de Género 2025 (CCB Bogotá).

    FEX: 'FACTOR DE EXPANSIÓN'
    Columnas clave: LOCALIDAD, P5 (cuidado), P56 (irrespeto), P25 (cuenta bancaria).
    """
    df = _try_read_csv(GENERO_PATH, low_memory=False)
    if verbose:
        _info(df, "Género-2025")
        fex_col = "FACTOR DE EXPANSIÓN"
        if fex_col in df.columns:
            print(f"    FEX='{fex_col}', mean={df[fex_col].mean():.1f}")
    return df


def load_ecn_2024(verbose: bool = True) -> pd.DataFrame:
    """
    Carga la ECN 2024 (Encuesta de Clima de Negocios, CCB Bogotá).

    FEX: 'FACTOR_TOTAL' (después de normalizar: 'factor_total').
    Columnas clave: p42 (percepción), p43 (victimización), p46 (denuncia).
    """
    df = _try_read_csv(ECN_2024_PATH, low_memory=False)
    if verbose:
        _info(df, "ECN-2024")
    return df


def load_dinamica_empresarial(verbose: bool = True) -> pd.DataFrame:
    """
    Carga la Dinámica Empresarial Bogotá 2026 (Secretaría Desarrollo Económico).

    Sin FEX (datos censales agregados por CCB).
    Columnas: Periodo, Mes, Localidad, 'Tamaño empresarial',
              'Sexo del representante legal',
              'Número de empresas vigentes',
              'Número de empresas creadas año corrido',
              'Número de empresas canceladas año corrido'
    """
    df = _try_read_csv(DINAMICA_PATH, low_memory=False)
    if verbose:
        _info(df, "Dinámica-Empresarial")
        total_v = df["Número de empresas vigentes"].sum()
        print(f"    Total vigentes (suma bruta): {total_v:,.0f}")
    return df


def load_registro_mercantil_2025(verbose: bool = True) -> pd.DataFrame:
    """
    Carga y concatena los chunks del Registro Mercantil 2025.

    Sin FEX (datos censales del CCB).
    Columnas clave: EstadoMatrícula, Genero, TipoCategoría, LocalidadComercial, Activos.
    """
    chunk_files = sorted(glob.glob(str(RM_CHUNKS_DIR / "*.csv")))
    if not chunk_files:
        print(f"  ADVERTENCIA: No se encontraron chunks en {RM_CHUNKS_DIR}")
        return pd.DataFrame()

    frames = [_try_read_csv(Path(f), low_memory=False) for f in chunk_files]
    df = pd.concat(frames, ignore_index=True)
    if verbose:
        _info(df, "RM-2025")
        print(f"    Genero: {df['Genero'].value_counts().to_dict()}")
    return df


def load_omeg(verbose: bool = True) -> dict[str, pd.DataFrame]:
    """
    Carga las tres bases OMEG.

    Retorna dict con claves: 'linea_purpura', 'feminicidio', 'siedco'.
    Sin FEX (datos administrativos).
    """
    result = {}
    for key, path in [
        ("linea_purpura", OMEG_LP_PATH),
        ("feminicidio",   OMEG_FEM_PATH),
        ("siedco",        OMEG_SIED_PATH),
    ]:
        if path.exists():
            df = _try_read_csv(path, low_memory=False)
            result[key] = df
            if verbose:
                print(f"  OMEG [{key}]: {len(df):,} registros")
        else:
            print(f"  ADVERTENCIA: No se encontró {path}")
            result[key] = pd.DataFrame()
    return result


def load_ecsc_cuadro(numero: int, verbose: bool = True) -> pd.DataFrame:
    """
    Carga un cuadro de la ECSC 2024 (DANE).

    Parámetros:
      numero: número del cuadro (1-36)

    Retorna DataFrame sin encabezados procesados (tabla cruda).
    """
    path = ECSC_CUADROS / f"anex_ecsc_2024_Cuadro_{numero}.csv"
    if not path.exists():
        print(f"  ADVERTENCIA: No se encontró {path}")
        return pd.DataFrame()
    df = _try_read_csv(path, header=None, low_memory=False)
    if verbose:
        print(f"  ECSC Cuadro {numero}: {df.shape}")
    return df


def extraer_ciudad_ecsc(cuadro_num: int, col_idx: int = 2) -> pd.DataFrame:
    """
    Extrae datos por ciudad del cuadro ECSC indicado.

    Las filas de las 13 ciudades comienzan en la fila 15 (0-indexed).
    col_idx: índice de la columna de porcentaje total (por defecto 2).

    Retorna DataFrame con columnas ['ciudad', 'valor_pct'].
    """
    df = load_ecsc_cuadro(cuadro_num, verbose=False)
    if df.empty:
        return pd.DataFrame()

    # Filas 15 a 27 (13 ciudades) en el cuadro estándar
    filas_inicio = 15
    rows = []
    ciudad_idx = 0
    for i in range(filas_inicio, min(filas_inicio + 20, len(df))):
        val_ciudad = df.iloc[i, 0]
        if pd.isna(val_ciudad):
            continue
        if ciudad_idx >= len(CIUDADES_ECSC):
            break
        ciudad_nombre = CIUDADES_ECSC[ciudad_idx]
        try:
            pct = float(df.iloc[i, col_idx])
        except (ValueError, TypeError):
            pct = float("nan")
        rows.append({"ciudad": ciudad_nombre, "valor_pct": pct})
        ciudad_idx += 1

    return pd.DataFrame(rows)
