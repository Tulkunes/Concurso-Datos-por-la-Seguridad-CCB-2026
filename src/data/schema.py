"""
Esquema de variables clave por fuente de datos.
DataJam 2026 — Reto 1: Seguridad Empresarial

Documenta nombres de columnas, tipos, columna FEX y categorías clave
para cada encuesta utilizada en el análisis.
"""

from __future__ import annotations
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent

# ============================================================================
# RUTAS DE DATOS
# ============================================================================
DATABASES = ROOT / "databases"
OUTPUTS   = ROOT / "outputs"

EPV_2024_PATH   = DATABASES / "epv" / "2024" / "base_epv_2024.csv"
EPV_DICT_2024   = DATABASES / "epv" / "2024" / "diccionario_epv_2024.csv"
GENERO_PATH     = DATABASES / "genero_2025" / "base_genero_2025.csv"
ECN_2024_PATH   = DATABASES / "ecn" / "2024" / "base_ecn_2024.csv"
DINAMICA_PATH   = DATABASES / "desarrollo_economico" / "dinamica_empresarial_bogota_2026.csv"
RM_CHUNKS_DIR   = DATABASES / "registro_mercantil_2025" / "chunks"
OMEG_LP_PATH    = DATABASES / "omeg" / "omeg_linea_purpura.csv"
OMEG_FEM_PATH   = DATABASES / "omeg" / "omeg_riesgo_feminicidio.csv"
OMEG_SIED_PATH  = DATABASES / "omeg" / "omeg_siedco_delitos_mujer.csv"
ECSC_CUADROS    = DATABASES / "ecsc" / "cuadros"

# ============================================================================
# EPV 2024 — Encuesta de Percepción y Victimización (Bogotá, CCB)
# ============================================================================
EPV_2024 = {
    "fex_col": "FACTOR",
    "localidad_col": "LOCALIDAD",
    "sexo_col": "SEXO",          # 1=Hombre, 2=Mujer
    # Percepción: 1=Seguro, 2=Inseguro
    "percep_barrio_col": "P102",
    "percep_ciudad_col": "P103",
    # Escala 1-5 percepción (1=muy inseguro, 5=muy seguro)
    "percep_barrio_escala": "P1021",
    "percep_ciudad_escala": "P1031",
    # Victimización: 1=Sí fue víctima, 2=No
    "victimizacion_col": "P203",
    # Testigo delito: 1=Sí, 2=No (NO es victimización)
    "testigo_col": "P121",
    # Denuncia (entre víctimas): 1=Sí, 2=No  — sub-pregunta de P203
    # Ver P2041 etc. (razones de no denuncia)
    # Llamó al 123
    "llamo_123_col": "P305",
    # Acudió a la Policía: 1=Sí
    "acudio_policia_col": "P417",
    # Satisfacción atención policial (1-5)
    "satisf_policia_col": "P421",
    # Localidades de Bogotá: 1–19 (excluir 20=Sumapaz)
    "localidades_validas": list(range(1, 20)),
}

# ============================================================================
# GENERO 2025 — Encuesta de Género (CCB)
# ============================================================================
GENERO_2025 = {
    "fex_col": "FACTOR DE EXPANSIÓN",
    "localidad_col": "LOCALIDAD",
    # Actividades de cuidado: 1=Sí, 2=No
    "cuidado_col": "P5. ¿Dedica tiempo semanalmente a las siguientes actividades de cuidado en el hogar sin que le paguen por ello (incluyendo fines de semana)?",
    # Irrespeto en calle/transporte: 1=Sí, 2=No
    "irrespeto_col": "P56. ¿Se ha sentido irrespetado(a) en la calle o transporte público con comentarios inapropiados relacionados con el hecho de ser_____?",
    # Cuenta bancaria: 1=Sí, 2=No
    "cuenta_bancaria_col": "P25. ¿Tiene o ha tenido cuenta de ahorros o corriente en una entidad bancaria?",
}

# ============================================================================
# DINÁMICA EMPRESARIAL 2026 (Bogotá — Secretaría de Desarrollo Económico)
# ============================================================================
DINAMICA = {
    "sexo_col": "Sexo del representante legal",  # Masculino/Femenino/Indeterminado
    "tamano_col": "Tamaño empresarial",           # Microempresa/Pequeña/Mediana/Grande
    "vigentes_col": "Número de empresas vigentes",
    "creadas_col": "Número de empresas creadas año corrido",
    "canceladas_col": "Número de empresas canceladas año corrido",
    "localidad_col": "Localidad",
    "periodo_col": "Periodo",
    "mes_col": "Mes",
    # Categorías sexo
    "sexo_fem": "Femenino",
    "sexo_mas": "Masculino",
    # Categorías tamaño
    "micro": "Microempresa",
    "pequena": "Pequeña",
    "mediana": "Mediana",
    "grande": "Grande",
}

# ============================================================================
# ECSC 2024 — Encuesta de Convivencia y Seguridad Ciudadana (DANE)
# Datos de cuadros agregados (no hay microdatos CSV)
# ============================================================================
ECSC_CUADROS_INFO = {
    # cuadro: (descripción, fila Bogotá 0-indexed, col % total 0-indexed)
    "Cuadro_5":  ("Victimización personas 15+ años", 16, 2),
    "Cuadro_32": ("Percepción inseguridad ciudad",   16, 2),
    "Cuadro_34": ("Percepción inseguridad barrio",   16, 2),
    # 13 ciudades, filas de datos: rows 15-27 (0-indexed)
    # Columna 0 = nombre ciudad, col 1 = población (miles), col 2 = %
}

CIUDADES_ECSC = [
    "Barranquilla", "Bogotá D.C.", "Bucaramanga", "Cali", "Cartagena",
    "Cúcuta", "Ibagué", "Manizales", "Medellín", "Montería",
    "Pasto", "Pereira", "Villavicencio",
]

# ============================================================================
# REGISTRO MERCANTIL 2025 (CCB — chunks)
# ============================================================================
RM_2025 = {
    "estado_col": "EstadoMatrícula",   # MA=Activa, IA=Inactiva/Cancelada
    "genero_col": "Genero",            # Masculino/Femenino/-
    "tipo_col":   "TipoCategoría",     # 1=Persona Natural, 2=Persona Jurídica
    "localidad_col": "LocalidadComercial",
    "activos_col": "Activos",
    "tamano_col":  "Categoria",        # 1 PRINCIPAL / 0 N/A
}

# ============================================================================
# OMEG — Observatorio de Mujeres y Equidad de Género (Bogotá)
# ============================================================================
OMEG = {
    "linea_purpura_rows_esperadas": 219_990,
    "feminicidio_rows_esperadas":    12_183,
    "siedco_rows_esperadas":          4_677,
}
