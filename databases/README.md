# Bases de Datos — Inventario Completo

Referencia única de todas las bases de datos disponibles para el proyecto DataJam 2026, Reto 1: Seguridad Empresarial. Cada carpeta dentro de `databases/` contiene una fuente de datos distinta. Este archivo describe qué hay en cada una, sus variables clave, particularidades y cómo usarlas.

> **Carga programática**: Usa `src/utils/data_loader.py` para cargar ECN, EPV y otras bases con manejo automático de encoding, FEX y normalización. Ver también `src/utils/config.py` para rutas.

---

## Tabla Resumen

| Carpeta | Base | Período | Unidad | Filas (aprox.) | FEX | Localidad |
|---------|------|---------|--------|----------------|-----|-----------|
| `ecn/` | Encuesta Clima de Negocios | 2020–2024 | Empresa | ~11,625 | Sí (varía/año) | ❌ |
| `epv/` | Encuesta Percepción y Victimización | 2021–2025 | Persona/Hogar | ~78,955 | Sí (varía/año) | ✅ |
| `genero_2025/` | Encuesta de Género | 2025 | Persona | 14,010 | Sí | ✅ |
| `registro_mercantil_2024/` | Registro Mercantil CCB | 2024 | Empresa (censo) | 498,940 | No aplica | ✅ |
| `registro_mercantil_2025/` | Registro Mercantil CCB | 2025 | Empresa (censo) | 493,825 | No aplica | ✅ |
| `ecsc/` | ECSC DANE | 2023–2024 | Persona ≥15 | 100,298 | Ya expandido | ❌ (ciudad) |
| `siedco/` | SIEDCO Policía Nacional | 2018–2026 | Delito | ~21 filas/tabla | No aplica | ✅ |
| `rnmc/` | Registro Medidas Correctivas | 2020–2025 | Caso | 2,877,944 | No aplica | ✅ (UPZ) |
| `epc_bogota_como_vamos/` | EPC Bogotá Cómo Vamos | 2024–2025 | Persona | ~1,520 | Sí | ✅ |
| `corredores_2024/` | Encuesta Corredores Estratégicos | 2024 | Establecimiento | 2,107 | No identificado | ⚠️ (corredor) |
| `movilidad_2024/` | Encuesta Movilidad y Entornos | 2024 | Persona | 18,865 | No identificado | ✅ |
| `ppmyeg/` | PPMYEG (Género, línea base 2021) | 2021 | Persona | 18,109 | Sí (`fexp`) | ❌ (urbano/rural) |
| `desarrollo_economico/` | Dinámica Empresarial + Mercado Laboral | 2021–2026 | Empresa / Trimestre | 43,965 | No aplica | ✅ / ❌ |
| `geodata/` | GeoJSON + Población | 2005–2035 | Localidad/UPZ | Variable | No aplica | ✅ |
| `infraestructura_seguridad/` | CAI y Estaciones de Policía | ~2025 | Punto | 153 + 21 | No aplica | ✅ |
| `incidentes_reportados/` | Incidentes NUSE/SISC | 2018–2026 | Incidente | Variable | No aplica | ✅ (UPZ, cuadrante) |
| `seguridad_nocturna_mujeres/` | Índice Seguridad Nocturna | 2015–2019 | Punto evaluación | Variable | No aplica | ✅ |
| `genero_violencia/` | Violencia de Género por Localidad | 2025 | Localidad | ~80 filas | No aplica | ✅ |
| `violencia_genero/` | Violencia Intrafamiliar Georef. | 2025 | Localidad / Caso | 20 + descargable | No aplica | ✅ |
| `habitat_indicadores/` | Indicadores Hábitat | 2017–2022 | Localidad | Variable | No aplica | ✅ |
| `espacio_publico/` | Espacio Público Efectivo | 2012, 2017 | Localidad | 19 | No aplica | ✅ |
| `percepcion_condiciones/` | Percepción Condiciones de Vida | 2017, 2021 | Localidad | 210 | No aplica | ✅ |
| `problematicas_comunidad/` | Problemáticas Percibidas | 2017–2025 | Reporte ciudadano | 16,500 | No aplica | ✅ (barrio) |
| `vendedores_informales/` | RIVI Vendedores Informales | 2019 | Localidad | 21 | No aplica | ✅ |
| `medidas_correctivas/` | Medidas Correctivas Georef. | 2025–2026 | Infracción | 190 + descargable | No aplica | ✅ (UPZ) |
| `nuse_incidentes/` | Guía NUSE / Llamadas 123 | 2015–2026 | Incidente | Metadatos + descargable | No aplica | ✅ |
| `ccb_ecn/` | Informe CCB Clima de Negocios | 2023 | Documento | 1 MD | — | — |
| `ccb_epv/` | Informe CCB EPV | 2021 | Documento | 1 MD | — | — |
| `omeg/` | OMEG Delitos alto impacto víctima mujer | 2020–2026 | Delito | 4,677 | No aplica | ✅ |
| `omeg/` | OMEG Línea Púrpura Distrital | 2019–2026 | Registro atención | 219,990 | No aplica | ✅ |
| `omeg/` | OMEG Riesgo de Feminicidio | 2020–2026 | Valoración | 12,183 | No aplica | ✅ |

---

## Alineación Temporal

**Rango común ECN × EPV: 2021–2024** (4 años donde ambas encuestas obligatorias coinciden).

- ECN 2020 queda fuera porque EPV empieza en 2021.
- EPV 2025 sirve para proyecciones pero no tiene par en ECN.
- En **2024** coinciden 6 bases: ECN, EPV, Registro Mercantil, EPC BCV, Corredores, Movilidad — el año más rico para análisis cruzados.

---

## Variables de Enlace entre Bases

| Variable | ECN | EPV | Género | Reg. Mercantil | EPC BCV | RNMC | OMEG |
|----------|:---:|:---:|:------:|:--------------:|:-------:|:----:|:----:|
| Localidad | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Año | ✅ | ✅ | (2025) | ✅ | ✅ | ✅ | ✅ |
| Género | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ (víctima) |
| Sector económico | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ |
| Tamaño empresa | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ |
| Estrato | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ (LPD) |

El **Registro Mercantil** es la única base con localidad + sector + tamaño + género simultáneamente. Funciona como puente entre ECN (empresarial, sin localidad) y EPV (ciudadana, con localidad). Los datos **OMEG** complementan con indicadores de violencia basada en género (VBG) por localidad, permitiendo cruzar con IRET y dinámica empresarial.

---

## Bases Obligatorias (Reto 1)

### `ecn/` — Encuesta Clima de Negocios (CCB)

**Qué es**: Encuesta anual de la CCB a empresarios de Bogotá y municipios aledaños sobre percepción del clima de negocios, riesgos, inversión y expectativas.

**Archivos**: 5 bases CSV (una por año 2020–2024) + 6 diccionarios + 8 documentos de referencia. ~22.5 MB total.

**Variables clave**:
- `sector` / `F3`: Sector económico (Comercio, Industria, Servicios)
- `tamano` / `F4`: Tamaño de empresa (Micro, Pequeña, Mediana, Grande)
- Preguntas `p_p1` a `p_p71`: Percepción de riesgos, seguridad, inversión, ventas, empleo, expectativas
- FEX: `fexp` (2020), no encontrado (2021), `F.EXPANSIÓN` (2022), `PONDERA` (2023), `FACTOR_REGION`/`FACTOR_TOTAL` (2024)

**Particularidades**:
- **No tiene variable de localidad** dentro de Bogotá (solo municipio/región). Esto limita el cruce territorial con EPV.
- **No tiene variable de género** del empresario.
- Los nombres de columnas **cambian entre años** — necesitan normalización.
- 2023 tiene 4 hojas Excel; los datos están en "Sin Etiquetas" y "Con Etiquetas", NO en la hoja por defecto.
- Encoding varía: latin-1 (2020, 2022, 2023), ascii (2021), utf-8 (2024).
- Muchas variables con 60–80% de valores nulos (preguntas condicionales).
- Valores ≥ 90 generalmente indican NS/NR — filtrar antes de analizar.

**Uso en el proyecto**: Eje central del análisis empresarial. Permite medir cómo la inseguridad afecta decisiones de inversión, expectativas de ventas/empleo, y percepción de riesgo. Se cruza con EPV por año a nivel Bogotá (agregado).

---

### `epv/` — Encuesta de Percepción y Victimización (CCB)

**Qué es**: Encuesta anual de la CCB a ciudadanos de Bogotá sobre percepción de seguridad, victimización real, confianza institucional y condiciones del entorno.

**Archivos**: 5 bases CSV (una por año 2021–2025) + 5 diccionarios + 8 documentos. ~47.8 MB total.

**Variables clave**:
- `LOCALIDAD` (varía: `NOMBRE_LOCALIDAD` en 2023, capitalización diferente en 2025): 19 localidades de Bogotá
- `GENERO` (2021) / `SEXO` (2022–2024) / `A1` (2025): Género del encuestado
- `ESTRATO`: Estrato socioeconómico (1–6)
- `EDAD` / `P1_RANGO_EDAD`: Edad y rango etario
- Percepción: `P102`, `P103`, `P106`, `P109` — percepción de seguridad en barrio, localidad, ciudad
- Victimización: `P204_A-R`, `P206_A-R`, `P448_A-R` — indicadores binarios por tipo de delito
- Denuncia: `P214_A-R` — si el delito fue denunciado
- FEX: `FEX` (2021–2023, 2025), `FACTOR` (2024)

**Particularidades**:
- Completitud global baja (~28%) por preguntas condicionales (si no fue víctima, muchas preguntas quedan vacías).
- La muestra crece: 6,532 (2021) → 26,064 (2024) → 20,038 (2025).
- 2025 tiene estructura muy diferente: incluye variables operativas de campo (sector censal, manzana, vivienda vacía).
- Nombres de variables cambian entre años — usar `data_loader.py` para normalización.

**Uso en el proyecto**: Fuente principal para medir victimización real, percepción de inseguridad y brecha percepción-victimización (IBPV) por localidad, género y estrato. Se cruza con ECN por año a nivel Bogotá, y con Registro Mercantil por localidad.

---

### `genero_2025/` — Encuesta de Género 2025 (CCB)

**Qué es**: Encuesta bienal de la CCB sobre equidad de género, violencia, carga de cuidado, inclusión financiera y salud mental. Corte transversal único de 2025.

**Archivos**: 1 base CSV + 2 diccionarios + 2 documentos. ~15.7 MB total. 14,010 encuestados.

**Variables clave**:
- `LOCALIDAD`: 20 localidades de Bogotá
- `Usted se identifica como`: Identidad de género (Hombre/Mujer/Otro) — más detallada que sexo binario
- `N.S.E.`: Nivel socioeconómico (≈ estrato)
- `FACTOR DE EXPANSIÓN`: FEX (nombre con espacios y tilde)
- Carga de cuidado: `P5.x` — tiempo en actividades de cuidado (días/semana, horas/día)
- Empleo: `P9`–`P11` — cargo, teletrabajo, satisfacción laboral
- Discriminación: `P15`–`P17` — negociación salarial, discriminación laboral
- Acoso: `P14` — experiencias de acoso
- Salud mental: `P36`–`P40` — ansiedad, insomnio, depresión
- Inclusión financiera: `P25`–`P33` — cuentas bancarias, acceso a crédito
- `A7.3`: Experiencia empresarial de 10 años (puente conceptual con ECN)

**Particularidades**:
- Columnas "Unnamed" por errores de procesamiento del formulario original.
- Completitud global 59%, muy variable por columna (0.4% a 100%).
- Bloques repetidos de P5 (11 veces con diferentes patrones de respuesta).
- Valor 90 = NS/NR en algunas variables (no es NaN).
- El enfoque de género vale 15% de la calificación — esta base es crítica.

**Uso en el proyecto**: Perspectiva de género transversal. Brechas de percepción de seguridad por género, violencia de género, impacto en autonomía económica, salud mental e inclusión financiera. Se cruza con EPV 2025 por localidad y género.

---

## Bases Complementarias (proporcionadas por CCB)

### `registro_mercantil_2024/` y `registro_mercantil_2025/` — Registro Mercantil CCB

**Qué es**: Censo completo de empresas con matrícula mercantil activa en la jurisdicción de la CCB. No es muestra — es el universo de empresas registradas.

**Archivos**: 9 chunks CSV (2024, ~400 MB) y 8 chunks CSV (2025, ~346 MB).

**Variables clave**:
- `EstadoMatrícula`: Estado de la empresa (Activa, Cancelada, etc.)
- `LocalidadComercial`: Localidad del establecimiento — **única base con localidad + sector + tamaño + género**
- `Genero`: Género del propietario/representante legal
- `SECTOR_ECONOMICO` / `CiiuPrincipal` / `Sección`: Clasificación sectorial (múltiples niveles)
- `TamañoEmpresa`: Micro, Pequeña, Mediana, Grande
- `EstratoComercial`: Estrato del establecimiento
- Financieras: `Activos`, `PatrimonioNeto`, `IngresosActividadOrdinaria`, `ResultadoPeríodo`
- Empleo: `PersonalOcupado`
- 2025 añade: `CntMujeres` (conteo de mujeres), `ZonaPostalGeo`, `Proponente`

**Particularidades**:
- 92% microempresas. 55.6% Persona Natural, 40.3% SAS.
- Estrato faltante en ~9% de registros.
- CIIU secundarios (`Ciiu_2`, `Ciiu_3`, `Ciiu_4`) vacíos en 73–83% de registros.
- Campos financieros almacenados como strings — requieren conversión.
- 2025 tiene 51 columnas vs 66 en 2024 (se eliminaron algunos desgloses financieros).
- ~680 duplicados (2024), ~726 (2025).

**Uso en el proyecto**: Puente entre ECN y EPV. Permite territorializar el análisis empresarial por localidad. Análisis de género empresarial (participación femenina, brechas por sector/tamaño). Tasas de creación/cierre empresarial. Densidad empresarial por localidad.

---

### `epc_bogota_como_vamos/` — EPC Bogotá Cómo Vamos

**Qué es**: Encuesta de Percepción Ciudadana de Bogotá Cómo Vamos (Ipsos). Fuente independiente de la CCB para triangulación.

**Archivos**: 21 CSV + 2 documentos MD. Incluye EPC 2024 (771 variables, 1,521 personas) y EPC 2025 (164 columnas, 1,520 personas). ~14.2 MB total.

**Variables clave**:
- `Localidad` (19 localidades), `Sector`, `Zona`
- `Sexo` / `DMO_1`: Sexo al nacer
- `DMO_4_2`: Estrato
- `PONDERADOR`: Factor de expansión
- Seguridad: `CS2` (72 variantes), `CS2.1`
- Calidad de vida: `CV1`, `CO1`–`CO4` (confianza institucional)
- EPC 2024 es mucho más rica (771 variables vs 164 en 2025).

**Particularidades**:
- Muestra pequeña (~1,520) — no permite análisis granular por localidad.
- 771 columnas para 1,521 filas (2024) — muchas son desgloses de preguntas multi-respuesta.
- Separador punto y coma en algunos archivos.
- EPC 2024: encoding utf-8-sig. EPC 2025: ascii.

**Uso en el proyecto**: Triangulación independiente de percepción de seguridad. Validación cruzada con EPV. Confianza institucional y calidad de vida.

---

### `rnmc/` — Registro Nacional de Medidas Correctivas (Policía Nacional)

**Qué es**: Registro administrativo de contravenciones (no delitos) impuestas por la Policía Nacional. Cubre desde infracciones de tránsito hasta porte de armas y consumo de sustancias.

**Archivos**: 39 chunks CSV + 1 documento. ~1,664 MB total. 2,877,944 registros.

**Variables clave**:
- `ANIO`, `MES`, `DIA_SEMANA`, `FRANJA_HORARIA` (4 franjas: mañana, tarde, noche, madrugada)
- `COD_LOCALIDAD`, `NOMBRE_LOCALIDAD` (21 localidades)
- `COD_UPZ`, `NOMBRE_UPZ` (124 UPZ)
- Clasificación jerárquica: `TITULO` (15) → `CAPITULO` (5) → `ARTICULO` (39) → `COD_COMPORTAMIENTO` (62) → `DESCRIPCION_COMPORTAMIENTO` (283)

**Particularidades**:
- **74.3% de filas parecen duplicadas** — es esperado: cada medida genera múltiples registros por etapas del proceso (impuesta, notificada, apelada).
- Título 3 (seguridad/propiedad) 36%, Título 15 (movilidad) 27%, Título 4 (tranquilidad) 14%.
- Kennedy domina (12.3%). Sumapaz tiene solo 3 registros.
- Encoding de `ANTONIO NARIÑO` puede mostrar caracteres incorrectos.
- **No tiene variable de género.**

**Uso en el proyecto**: Proxy de desorden y conflictividad social por zona. Análisis temporal (patrones diarios/horarios). Mapa de calor de contravenciones por UPZ. Complementa SIEDCO (delitos) con infracciones menores. Componente del IRET.

---

### `corredores_2024/` — Encuesta Corredores Estratégicos

**Qué es**: Encuesta a establecimientos comerciales ubicados en los corredores de la Primera Línea del Metro y la Calle 13.

**Archivos**: 1 CSV + 2 documentos MD. 2,107 establecimientos, 312 variables. ~2.1 MB.

**Variables clave**:
- `TRAMO`: Sección del corredor
- `F5`: Sector económico (5 categorías)
- `F6`: Tamaño del establecimiento
- `P1`–`P5`: Empleados, mujeres, jóvenes, distribución
- `P28`: Percepción de seguridad (escala 1–5)
- `P29`–`P32`: Competencia informal, cumplimiento regulatorio, satisfacción

**Particularidades**:
- ~1/3 de las columnas son "Unnamed" (desgloses de respuestas multi-selección).
- P28 (seguridad) solo contestada por ~1/3 de los encuestados.
- Preguntas de parking/almacenamiento casi vacías (~94% nulos).
- No representativo de todo Bogotá — solo corredores específicos.

**Uso en el proyecto**: Análisis focalizado de corredores comerciales estratégicos. Percepción de seguridad en zonas de alto tránsito. Empleo y género en establecimientos de corredor.

---

### `movilidad_2024/` — Encuesta de Movilidad y Entornos Urbanos

**Qué es**: Encuesta sobre movilidad, uso del espacio público y percepción de seguridad en el transporte.

**Archivos**: 3 CSV + 1 documento MD. 18,865 encuestados, 843 variables. ~68.3 MB.

**Variables clave**:
- `Localidad` (19), `UPL` (29 unidades de planeamiento)
- `P1_1` a `P1_22`: 22 modos de transporte (carro 16.5%, bus 30.3%, metro 36.7%, bici 32.7%)
- `P3`, `P4`: Percepción de seguridad personal en transporte
- `P17`: Movilidad nocturna (8% del total)
- `P18_1`/`P18_2`: Seguridad nocturna de mujeres (distinta de percepción general)
- `P19_1`–`P19_3`: Tipos de inseguridad
- `P20_1`–`P20_6`: Estrategias de protección

**Particularidades**:
- Completitud global solo 24.3% — la encuesta tiene branching logic (muchas preguntas condicionales).
- 684 columnas float64 con tasas de respuesta muy variables.
- Módulos de seguridad nocturna (P17–P21) restringidos a viajeros nocturnos (~8% de la muestra).
- UPL tiene 29 valores (no las 19 localidades estándar).

**Uso en el proyecto**: Seguridad en transporte público. Barreras de movilidad nocturna para mujeres. Percepción de entornos urbanos. Complementa perspectiva de género.

---

### `ppmyeg/` — Encuesta Política Pública de Mujeres y Equidad de Género (2021)

**Qué es**: Línea de base 2021 sobre la situación de mujeres en Bogotá. Cubre empleo, violencia, participación cívica, salud reproductiva y autonomía económica.

**Archivos**: 4 CSV + 1 documento MD. 18,109 encuestadas, 351 variables. ~18.9 MB.

**Variables clave**:
- `fexp`: Factor de expansión (604 valores únicos) — **obligatorio para estimaciones**
- `cod_zona`: Urbano/Rural (solo 2 valores)
- `c2`–`c13`: Actividad económica, empleo, ingreso, cambios laborales
- `d1`: Identidad de género (4 categorías)
- `d3a`–`d3e`: Violencia de pareja (99–100% completitud — módulo obligatorio)
- `e1`–`e8`: Acoso sexual y seguridad en calle
- `g1`–`g7`: Participación cívica y política
- `h1`–`h31`: Vivienda y activos (proxy de nivel socioeconómico)

**Particularidades**:
- Alta ausencia de datos en módulos económicos (c6 empleo: 45.7% nulo — solo mujeres empleadas).
- `base_ppmyeg_2021_Hoja2.csv` tiene solo 6 filas (residuo de procesamiento).
- No tiene desagregación por localidad — solo urbano/rural.
- Violencia de pareja (d3a–d3e) tiene ~10–18% de prevalencia positiva.

**Uso en el proyecto**: Línea de base de género 2021 para comparar con Encuesta de Género 2025. Violencia de pareja y acoso callejero. Autonomía económica de mujeres. Participación cívica.

---

## Bases Externas (descargadas de fuentes públicas)

### `ecsc/` — Encuesta de Convivencia y Seguridad Ciudadana (DANE)

**Qué es**: Encuesta nacional del DANE sobre victimización, percepción de seguridad, confianza institucional y denuncia. Cubre 13 ciudades principales + agregados nacionales.

**Archivos**: 43 cuadros CSV + metadatos + documentos metodológicos. ~2.5 MB. Los datos ya vienen expandidos.

**Variables clave** (tablas agregadas, no microdatos):
- Tasas de victimización por ciudad y tipo de delito
- Percepción de inseguridad por ciudad
- Confianza en policía, justicia, autoridades
- Tasas de denuncia
- Desglose por sexo, edad, estrato

**Datos relevantes para Bogotá**:
- Victimización: 14.69% (2ª más alta de 13 ciudades; casi 2× el promedio nacional de 8.38%)
- Percepción de inseguridad: 78.69% (2ª después de Pasto 82.49%)
- **Paradoja de género**: Mujeres perciben más inseguridad (+3.65pp) pero sufren menos victimización (-3.27pp)
- Confianza en policía: solo 14.99% "mucho" (la más baja de 13 ciudades)
- Tasa de denuncia: 43.12% (superior al promedio nacional 30.77%)

**Particularidades**:
- Son tablas agregadas, no microdatos individuales.
- **No tiene desagregación por localidad** dentro de Bogotá (solo ciudad).
- Período de victimización: 2023. Percepción: 2024.

**Uso en el proyecto**: Benchmarking de Bogotá vs otras ciudades. Triangulación independiente con EPV. La paradoja de género es un hallazgo clave. Confianza institucional para el análisis prescriptivo.

---

### `siedco/` — SIEDCO (Policía Nacional) — Delitos de Alto Impacto

**Qué es**: Estadísticas oficiales de delitos de alto impacto reportados por la Policía Nacional, agregados por localidad y año.

**Archivos**: 12 cuadros CSV + 1 GeoJSON + 2 CSV adicionales. ~5.9 MB.

**Variables clave**:
- `Código Localidad`, `Nombre Localidad` (21 localidades)
- Por cada año (2018–2026): homicidios, lesiones personales, hurto a personas/residencias/automotores/bicicletas/celulares/motocicletas/comercio, delitos sexuales, violencia intrafamiliar
- Variación porcentual interanual

**Particularidades**:
- Solo 21 filas por tabla (una por localidad) — datos muy agregados.
- Completitud ~99.2% (registro administrativo).
- 2026 parcial (muchas columnas vacías).
- Variaciones extremas: hurto de celulares +7,800% en algunas localidades, otros -99%.

**Uso en el proyecto**: Serie temporal larga (2018–2026) de criminalidad por localidad. Mapas de calor de delitos. Componente del IRET. Validación de datos de percepción (EPV) vs criminalidad real.

---

### `desarrollo_economico/` — Dinámica Empresarial y Mercado Laboral

**Qué es**: Dos datasets de la Secretaría de Desarrollo Económico: dinámica empresarial por localidad y mercado laboral de Bogotá.

**Archivos**: `dinamica_empresarial_bogota_2026.xlsx` (43,907 filas) + `mercado_laboral_bogota_2026.xlsx` (58 filas).

**Variables clave — Dinámica Empresarial**:
- `Localidad` (19 + "Sin Localidad"), `Tamaño empresarial`, `Organización jurídica`
- `Sexo del representante legal` (Femenino/Masculino/Indeterminado)
- `Rama de actividad económica` (5 categorías)
- `Número de empresas vigentes/creadas/canceladas`
- Participación femenina: 38.8% total; 92.9% microempresas

**Variables clave — Mercado Laboral**:
- Trimestres móviles 2021–2025
- `Tasa de desocupacion`, `Tasa de informalidad DANE`
- Desempleo: 19.9% (ene-mar 2021) → 6.5% (oct-dic 2025)
- Informalidad estable ~35%

**Particularidades**:
- Dinámica empresarial: solo 2 períodos (sep-2025 solo Usme; ene-2026 completo).
- Mercado laboral: sin desagregación por localidad ni género — solo contexto macro.
- 91.7% nulos en columna de empresas creadas, 97.4% en canceladas (la mayoría de celdas no aplican).

**Uso en el proyecto**: Densidad empresarial por localidad para el IRET. Participación femenina empresarial. Contexto macroeconómico (desempleo, informalidad) para el informe.

---

### `geodata/` — Datos Geográficos

**Qué es**: Archivos geográficos de referencia para mapas y análisis espacial.

**Archivos**:
- `localidades_bogota.geojson`: 20 localidades (polígonos oficiales)
- `cuadrantes_policia.geojson`: 599 cuadrantes policiales con 27 propiedades
- `unidad_planeamiento_local.geojson`: 33 UPL (formato Esri, no GeoJSON estándar — requiere conversión)
- `camaras_salvavidas/`: Shapefile con 8 archivos componentes (92 cámaras)
- `poblacion_upz_2005_2035.csv`: 124,992 filas — población por UPZ, sexo, grupo de edad (2005–2035)

**Uso en el proyecto**: Geometrías base para mapas coropléticos. Denominadores poblacionales para tasas per cápita. Cobertura policial por cuadrante. Análisis espacial (Moran's I, KDE).

---

### `infraestructura_seguridad/` — CAI y Estaciones de Policía

**Qué es**: Conteo de CAI y estaciones de policía por localidad.

**Archivos**: `cai_por_localidad.json` + `estaciones_policia_por_localidad.json`.

**Datos clave**:
- 153 CAI en 90 de 112 UPZ (hay brechas en áreas periféricas)
- 21 estaciones en 18 localidades (faltan Teusaquillo y Sumapaz)
- Kennedy tiene más CAI (15), La Candelaria menos (2)
- Fontibón tiene 3 estaciones (incluye Aeropuerto)

**Uso en el proyecto**: Brecha de cobertura policial. Relación infraestructura de seguridad vs criminalidad. Componente del análisis prescriptivo.

---

### `incidentes_reportados/` — Incidentes NUSE/SISC

**Qué es**: Incidentes reportados al sistema NUSE/SISC, agregados por localidad, UPZ y cuadrante.

**Archivos**: 1 CSV (21 filas, 105 columnas) + 3 GeoJSON (por localidad, UPZ, cuadrante).

**Variables clave**: 8 tipos de incidente (Robo, Nocturnos, Operaciones Armadas, Contravenciones Menores, Drogas, Intrusión a Propiedad, Homicidios) × años 2018–2026 + variaciones.

**Particularidades**:
- 105 columnas por explosión dimensional (8 tipos × 8 años + variaciones + totales).
- Contravenciones Menores 2022 muestra ceros en todas las localidades (posible error de datos).

**Uso en el proyecto**: Tendencias temporales de criminalidad. Hotspots geográficos a nivel UPZ y cuadrante. Monitoreo de intervenciones de seguridad.

---

### `seguridad_nocturna_mujeres/` — Índice de Seguridad Nocturna

**Qué es**: Evaluación de seguridad nocturna para mujeres en puntos específicos de cada localidad.

**Archivos**: 1 CSV (20 filas) + 2 GeoJSON (puntos evaluados 2015 y 2019).

**Variables clave**: Índice desglosado en: iluminación, visibilidad, anonimato, presencia de personas/seguridad/transporte, estado del camino, uso mixto del suelo.

**Particularidades**: Datos de 2015–2019 (desactualizados). Solo ~20 puntos evaluados por localidad.

**Uso en el proyecto**: Diagnóstico de seguridad nocturna con perspectiva de género. Identificar corredores inseguros. Calidad del espacio público para mujeres.

---

### `genero_violencia/` — Violencia de Género por Localidad

**Qué es**: Estadísticas agregadas de violencia contra mujeres por localidad y tipo de delito.

**Archivos**: 4 CSV (~80 filas cada uno, 20 localidades × categoría):
- `mujeres_asesinatos_localidad.csv`
- `mujeres_delito_sexual_localidad.csv`
- `mujeres_lesiones_personales_localidad.csv`
- `mujeres_violencia_intrafamiliar_localidad.csv`

**Variables clave**: Total de casos, % del total ciudad, tasa por 100K mujeres, población femenina.

**Particularidades**: La Candelaria muestra tasas atípicamente altas (51.23 feminicidios/100K) — artefacto de denominador pequeño (1,900 mujeres).

**Uso en el proyecto**: Mapa de violencia de género. Localidades de alto riesgo. Complemento de la perspectiva de género.

---

### `violencia_genero/` — Violencia Intrafamiliar Georreferenciada

**Qué es**: Violencia intrafamiliar contra mujeres, georreferenciada por localidad.

**Archivos**: `violencia_intrafamiliar_mujeres_localidad_2025.geojson` (20 localidades) + archivo descargable `violencia_intrafamiliar_bogota.csv` (~100 MB, casos individuales, no incluido en git).

**Uso en el proyecto**: Mapas de violencia intrafamiliar. Análisis temporal y tipológico. Perspectiva de género.

---

### `habitat_indicadores/` — Indicadores de Hábitat

**Qué es**: Indicadores de calidad de vida, vivienda y economía por localidad.

**Archivos**: 3 CSV — diagnósticos por localidad (1,400 filas), calidad de vida (228 filas), indicadores económicos (380 filas).

**Variables clave**: 26 indicadores diagnósticos, 12 de calidad de vida (acceso a servicios, déficit, pobreza multidimensional), 20 económicos (pobreza, densidad empresarial, ingreso, formalidad).

**Particularidades**: Mezcla de conteos, tasas y porcentajes sin normalización clara. 30% de nulos en datos económicos. Período 2017–2022.

**Uso en el proyecto**: Contexto socioeconómico por localidad. Variables de control en modelos. Diagnóstico de desigualdad territorial.

---

### `espacio_publico/` — Espacio Público Efectivo

**Qué es**: Indicador de espacio público efectivo por localidad.

**Archivos**: `indicador_espacio_publico_localidad.geojson` (19 localidades, excluye Sumapaz).

**Variables clave**: EPT (espacio público total), EPE (efectivo), EPV (disponible) para 2012 y 2017. Ranking 1–5.

**Uso en el proyecto**: Equidad de espacio público. Proxy de calidad urbana para modelos de percepción.

---

### `percepcion_condiciones/` — Percepción de Condiciones de Vida

**Qué es**: Distribución de percepción de condiciones de vida por localidad.

**Archivos**: 1 CSV (210 filas). Años 2017 y 2021.

**Particularidades**: **Porcentajes almacenados como strings** con coma decimal ("0,0", "1,4") — requieren conversión. Solo 2 puntos temporales.

**Uso en el proyecto**: Línea base de satisfacción ciudadana. Complemento de análisis de calidad de vida.

---

### `problematicas_comunidad/` — Problemáticas Percibidas por la Comunidad

**Qué es**: Reportes ciudadanos de problemáticas por barrio/localidad.

**Archivos**: 1 CSV principal (16,500 filas) + 9 CSV de subconjuntos por categoría.

**Variables clave**: 21 categorías de problema (residuos 23.9%, seguridad 7.5%), 95 subcategorías, fuente de notificación (JAC 43.9%, anónimo 18.4%), barrio (3,500 únicos), semana epidemiológica.

**Particularidades**: 621 filas duplicadas. Residuos/saneamiento domina; seguridad es solo 7.5%.

**Uso en el proyecto**: Percepción comunitaria vs estadísticas oficiales. Prioridades ciudadanas por barrio.

---

### `vendedores_informales/` — RIVI Vendedores Informales

**Qué es**: Conteo de vendedores informales por localidad (2019).

**Archivos**: 1 CSV (21 filas). Total: ~46,700 vendedores.

**Particularidades**: **Requiere normalización de nombres**: "Santa fé" → "Santa Fe", "Candelaria" → "La Candelaria", "Rafael Uribe" → "Rafael Uribe Uribe". Dato único de 2019.

**Uso en el proyecto**: Mapeo de economía informal. Proxy de precariedad laboral por localidad.

---

### `medidas_correctivas/` — Medidas Correctivas Georreferenciadas

**Qué es**: Medidas correctivas recientes (enero 2025 vs 2026) georreferenciadas.

**Archivos**: `CRNLoc.geojson` (190 features, 24.1 MB). Descargables: `CRNSCAT.geojson` + `CRNUPZ.geojson` (~39 MB).

**Variables clave**: Ranking por artículo, conteo, tipo de infracción (10 artículos), descripción, comparación mensual.

**Uso en el proyecto**: Mapeo de enforcement policial. Priorización espacial de infracciones.

---

### `nuse_incidentes/` — Guía NUSE / Llamadas 123

**Qué es**: Metadatos y guía de tipificación de incidentes del sistema de emergencias 123. El archivo completo de llamadas (~104 MB) se descarga por separado.

**Archivos en repo**: `definicion_campos.csv`, `guia_tipificacion_incidentes.csv` (95 tipos), `metadatos.csv`. Descargable: `llamadas_nuse_123_2015_2026.csv`.

**Variables del archivo descargable**: `ANIO`, `MES`, `COD_LOCALIDAD`, `LOCALIDAD`, `COD_INCIDENTE`, `INCIDENTE`, `CANT_INCIDENTES`.

**Particularidades**: NUSE cubre 95 tipos de incidente (médicos, accidentes, seguridad, ambientales) — mucho más amplio que SIEDCO (solo delitos). El archivo completo no está en git.

**Uso en el proyecto**: Tendencias de emergencias. Carga de diferentes tipos de incidente. Comparación con datos de criminalidad.

---

### `ccb_ecn/` — Informe CCB Clima de Negocios

**Qué es**: Documento markdown con el informe oficial de la CCB sobre la Encuesta Clima de Negocios 2023.

**Archivos**: `clima_negocios_2023.md` (31 KB).

**Uso en el proyecto**: Referencia narrativa y hallazgos oficiales de la CCB sobre clima empresarial.

---

### `ccb_epv/` — Informe CCB EPV

**Qué es**: Documento markdown con el informe oficial de la CCB sobre la Encuesta de Percepción y Victimización 2021.

**Archivos**: `epv_2021.md` (20 KB).

**Uso en el proyecto**: Referencia narrativa y hallazgos oficiales de la CCB sobre percepción y victimización.

---

### `omeg/` — OMEG: Observatorio de Mujeres y Equidad de Género

**Qué es**: Datos del Observatorio de Mujeres y Equidad de Género (OMEG) de la Secretaría Distrital de la Mujer. Tres fuentes complementarias sobre violencia basada en género (VBG) en Bogotá.

**Origen**: https://omegindicadores.sdmujer.gov.co — Ficha técnica: v-medicina-legal-2023-02-25.pdf

**Archivos** (3 CSVs, ~47 MB total):

| Archivo | Fuente original | Período | Registros | Unidad |
|---------|----------------|---------|-----------|--------|
| `omeg_siedco_delitos_mujer.csv` | SIEDCO (Policía Nacional) vía OMEG | 2020–2026 | 4,677 | Delito con víctima mujer × localidad × mes |
| `omeg_linea_purpura.csv` | Línea Púrpura Distrital (SDMujer) | 2019–2026 | 219,990 | Registro de atención individual |
| `omeg_riesgo_feminicidio.csv` | Medicina Legal vía OMEG | 2020–2026 | 12,183 | Valoración de riesgo de feminicidio |

**Variables clave**:

**SIEDCO (delitos víctima mujer)**:
- `Localidad`: Localidad de Bogotá (formato "01-Usaquén")
- `Año`, `Mes`: Período del delito
- `Hecho`: Tipo de delito (Asesinatos, Delito sexual, Lesiones personales, Violencia intrafamiliar)
- `Casos`: Número de casos

**Línea Púrpura Distrital**:
- `Localidad Residencia`: Localidad de la persona atendida
- `Año`, `Mes`: Período
- `Sexo`, `Edad_quinquenales`, `Estrato`: Perfil demográfico
- `Violencias`: Tipo(s) de violencia (económica, física, psicológica, sexual, etc.)
- `Tipo de registro`: Atención, Seguimiento, Seguimiento Fallido
- `Relación de agresor`: Vínculo con el agresor (De Pareja, Familiar, etc.)
- `Orientación Sexual`, `Identidad de Género`, `Tiene Discapacidad`: Variables interseccionales

**Riesgo de Feminicidio (Medicina Legal)**:
- `localidad del Hecho`: Localidad donde ocurrió el hecho
- `Año`, `Mes`: Período de la valoración
- `Edad`, `Grupos quinquenales`: Edad de la víctima
- `Riesgo`: Nivel de riesgo (Extremo, Grave, Moderado, Variable)
- `Estado conyugal`, `Escolaridad`: Perfil socioeconómico

**FEX**: No aplica (registros administrativos, no encuestas muestrales).

**Particularidades**:
- SIEDCO OMEG filtra solo víctimas mujeres del mismo SIEDCO general (que ya está en `siedco/`).
- Línea Púrpura es el dataset más grande (~45 MB). Incluye variables interseccionales únicas.
- Riesgo de feminicidio clasifica en 4 niveles; 2024-2025 muestran incremento significativo.
- Las tres fuentes comparten localidad como variable de enlace, permitiendo construir un **índice compuesto de VBG** por localidad.

**Carga programática**: `from utils.data_loader import load_omeg_siedco, load_omeg_linea_purpura, load_omeg_riesgo_feminicidio`

**Script de análisis**: `src/analysis/36_omeg_violencia_genero.py`

---

## Datos Grandes (requieren descarga)

Estos archivos no están en git por su tamaño. Se descargan con `uv run python src/utils/descargar_datos_grandes.py`.

| Archivo | Tamaño | Ubicación | Descripción |
|---------|--------|-----------|-------------|
| `encuesta_multiproposito_2021.csv` | ~1.2 GB | `databases/encuesta_multiproposito/` | Encuesta Multipropósito DANE 2021 — variables de control para modelos (vivienda, educación, salud, empleo) |
| `variables_adicionales_em2021.csv` | ~101 MB | `databases/encuesta_multiproposito/` | Variables adicionales de la Encuesta Multipropósito |
| `llamadas_nuse_123_2015_2026.csv` | ~104 MB | `databases/nuse_incidentes/` | Llamadas al 123 por localidad, tipo y mes (2015–2026) |
| `violencia_intrafamiliar_bogota.csv` | ~100 MB | `databases/violencia_genero/` | Casos individuales de violencia intrafamiliar georreferenciados |
| `Esoc.csv` | ~80 MB | `databases/estratificacion/` | Estratificación socioeconómica por manzana censal |
| `CRNSCAT.geojson` + `CRNUPZ.geojson` | ~39 MB | `databases/medidas_correctivas/` | Medidas correctivas a nivel SCAT y UPZ |

---

## Factor de Expansión (FEX) — Referencia Rápida

| Base | Año | Columna FEX |
|------|-----|-------------|
| ECN | 2020 | `fexp` |
| ECN | 2021 | **No encontrado** ⚠️ |
| ECN | 2022 | `F.EXPANSIÓN` |
| ECN | 2023 | `PONDERA` |
| ECN | 2024 | `FACTOR_REGION` / `FACTOR_TOTAL` |
| EPV | 2021–2023, 2025 | `FEX` |
| EPV | 2024 | `FACTOR` |
| Género 2025 | 2025 | `FACTOR DE EXPANSIÓN` |
| PPMYEG | 2021 | `fexp` |
| EPC BCV | 2024–2025 | `PONDERADOR` |
| Registro Mercantil | — | No aplica (censo) |
| RNMC | — | No aplica (registro) |
| ECSC | — | Ya expandido en tablas |

**Regla**: SIEMPRE aplicar FEX en estimaciones poblacionales. Sin FEX, los resultados no son representativos.

---

## Encoding de Archivos

| Base | Encoding |
|------|----------|
| ECN 2020, 2022, 2023 | `latin-1` |
| ECN 2021, EPV 2021, 2023 | `ascii` |
| ECN 2024, EPV 2022, 2024, 2025 | `utf-8` |
| EPC BCV 2024, Género 2025 | `utf-8-sig` |
| RNMC, SIEDCO, Registro Mercantil | `utf-8` |
| OMEG (todos) | `utf-8` |

Usar `data_loader.py` maneja esto automáticamente.
