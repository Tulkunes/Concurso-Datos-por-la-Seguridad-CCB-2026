# Diccionario de Variables — RNMC (Registro Nacional de Medidas Correctivas)

Archivo: `RNMC_anon_V2.csv` (anonimizado, versión 2)

## Variables

| # | Variable | Descripción |
|---|----------|-------------|
| 1 | `ANIO` | Año del registro |
| 2 | `MES` | Mes del registro (01-12) |
| 3 | `DIA_SEMANA` | Día de la semana (LUNES, MARTES, etc.) |
| 4 | `FRANJA_HORARIA` | Franja horaria (MADRUGADA, MAÑANA, TARDE, NOCHE) |
| 5 | `COD_LOCALIDAD` | Código numérico de la localidad |
| 6 | `NOMBRE_LOCALIDAD` | Nombre de la localidad de Bogotá |
| 7 | `COD_UPZ` | Código de la Unidad de Planeamiento Zonal (UPZ) |
| 8 | `NOMBRE_UPZ` | Nombre de la UPZ |
| 9 | `TITULO` | Título del Código de Policía aplicado |
| 10 | `DESCRIPCION_TITULO` | Descripción del título |
| 11 | `CAPITULO` | Capítulo del Código de Policía |
| 12 | `DESCRIPCION_CAPITULO` | Descripción del capítulo |
| 13 | `ARTICULO` | Artículo aplicado |
| 14 | `DESCRIPCION_ARTICULO` | Descripción del artículo |
| 15 | `COD_COMPORTAMIENTO` | Código del comportamiento contrario a la convivencia |
| 16 | `DESCRIPCION_COMPORTAMIENTO` | Descripción detallada del comportamiento |

## Notas

- Fuente: Policía Nacional de Colombia — Sistema RNMC
- Período: 2020 en adelante
- La base fue anonimizada (sin datos personales)
- Cada registro representa una medida correctiva aplicada en Bogotá
- Las variables geográficas permiten análisis por localidad y UPZ
