# Proyecto Grupo 9 — MCDI501

Análisis exploratorio, inferencial, de validación por remuestreo y de modelamiento predictivo de la enfermedad renal crónica (ERC) a partir del conjunto *Chronic Kidney Disease* del UCI Machine Learning Repository. La pregunta que orienta el trabajo es si exámenes simples y de bajo costo, disponibles en la atención primaria, permiten decidir qué pacientes conviene derivar a nefrología.

Proyecto del curso *Estadística Computacional para la Toma de Decisiones* (MCDI501), Magíster en Ciencia de Datos e Inteligencia Artificial, Universidad Andrés Bello. Docente: Jean Paul Maidana González.

## Integrantes

- Christian Abarca Araya (@cabarca03)
- Vicente Agosin Orellana (@VicenteAO-1)
- Daniel Valdivia Tapia (@Daniel-Val01)

## Datos

- **Fuente:** Rubini, L., Soundarapandian, P. y Eswaran, P. (2015). *Chronic Kidney Disease* [conjunto de datos]. UCI Machine Learning Repository. https://doi.org/10.24432/C5G020
- **Tamaño:** 400 pacientes, 24 variables explicativas y una variable objetivo (`class`: `ckd` / `notckd`).
- **Obtención:**
  - El notebook de la S1 descarga los datos directamente con la librería `ucimlrepo` (`fetch_ucirepo(id=336)`).
  - Para que los resultados de la S2 en adelante sean exactamente reproducibles, la base cruda se versiona en `data/ckd_raw.csv`, junto con su huella `data/ckd_raw.sha256` (SHA-256 `b2a110ee…5989ee10`). El notebook de la S2 verifica que parte de las mismas cifras de la S1 antes de ejecutar cualquier experimento.

## Estructura del repositorio

```
proyecto-grupo9-mcdi501/
├── data/
│   ├── ckd_raw.csv              Base cruda (UCI id 336), compartida por S1, S2 y S3
│   └── ckd_raw.sha256           Huella SHA-256 de la base
├── S1/
│   ├── sumativa1_ckd.ipynb      Sumativa 1: preparación, descriptiva, IC, pruebas de hipótesis y correlaciones
│   └── Informe_Formativa1_CKD.docx / .pdf
├── S2/
│   ├── sumativa2_remuestreo.ipynb          Sumativa 2: bootstrap, permutación, correlaciones, Monte Carlo y robustez
│   ├── Informe_Sumativa2_CKD_Grupo9.pdf / .docx
│   ├── resultados_validados.csv / .md      Reporte de resultados validados (entrada para la S3)
│   ├── figures/                            Figuras del informe (fig_*.png)
│   └── tables/                             Tablas de resultados (CSV)
├── S3/
│   ├── sumativa3_modelamiento.ipynb        Sumativa 3: imputación, regresión logística, bootstrap y diagnósticos
│   ├── Informe_Sumativa3_CKD_Grupo9.pdf / .docx
│   ├── figures/                            Figuras del informe
│   └── tables/                             Tablas de resultados (CSV)
├── requirements.txt             Librerías y versiones usadas
├── .gitignore                   Archivos que Git no sube (entorno virtual, temporales)
└── README.md                    Este documento
```

## Cómo reproducir el análisis

**Versión de Python:** 3.13 o superior (la S1 se ejecutó con Python 3.13.14 y la S2 con Python 3.14.6).

1. Clonar el repositorio y abrir la carpeta en VS Code.
2. Crear y activar un entorno virtual:

   ```
   python -m venv .venv
   source .venv/Scripts/activate   # Windows (Git Bash)
   .venv\Scripts\activate          # Windows (PowerShell/CMD)
   source .venv/bin/activate       # macOS / Linux
   ```

3. Instalar las dependencias:

   ```
   python -m pip install -r requirements.txt
   ```

4. Abrir el notebook de la evaluación (`S1/sumativa1_ckd.ipynb`, `S2/sumativa2_remuestreo.ipynb` o `S3/sumativa3_modelamiento.ipynb`), seleccionar el kernel `.venv` y ejecutar **Run All**.

**Reproducibilidad.**
- La S1 no usa procedimientos aleatorios.
- La S2 sí los usa: bootstrap, permutaciones y Monte Carlo. Cada experimento tiene su propio generador derivado de la semilla 2026 (`np.random.default_rng([2026, k])`), de modo que los resultados son idénticos en cada ejecución y cada bloque es independiente de los demás.
- El notebook de la S2 busca `data/ckd_raw.csv` desde su carpeta hacia arriba. Escribe sus resultados en `S2/figures/`, `S2/tables/` y `S2/resultados_validados.*`.

## Sumativa 2 — Validación por remuestreo y simulación

El notebook `S2/sumativa2_remuestreo.ipynb` valida, sin los supuestos de la teoría clásica, los resultados de la S1. Sigue a las tres variables analizadas en profundidad en la S1: hemoglobina (`hemo`), creatinina (`sc`) y glucosa (`bgr`).

| Sección | Qué se valida | Técnica |
|---|---|---|
| 1 | IC de las medias y la proporción de la S1 (+ creatinina y glucosa como casos de estrés) | Bootstrap percentil y BCa, B = 10.000 |
| 2 | Prueba t de Welch de hemoglobina; creatinina y glucosa por grupo | Test de permutación, 10.000 permutaciones |
| 3 | Correlaciones de Spearman de la S1 | IC bootstrap de pares, B = 10.000 |
| 4 | Regla de tamizaje con hemoglobina (parámetros de la S1) | Monte Carlo, 10.000 iteraciones + convergencia + escenarios por tamaño |
| 5 | Sensibilidad a observaciones influyentes, atípicos y supuestos | Jackknife, estimadores robustos, distribuciones alternativas, tornado |
| 6 | Reporte de resultados validados para la S3 | `S2/resultados_validados.csv` / `.md` |

## Sumativa 3 — Modelamiento predictivo integrado

El notebook `S3/sumativa3_modelamiento.ipynb` integra lo obtenido en la S1 y la S2 en un modelo para decidir a quién derivar a nefrología. Usa una partición 70/30 estratificada y la semilla 2026, y escribe sus resultados en `S3/figures/` y `S3/tables/`.

| Sección | Qué se hace | Técnica |
|---|---|---|
| 1 | Manejo de datos faltantes | Imputación por regresión ajustada en entrenamiento, comparada con eliminación y mediana |
| 2.1–2.3 | Clasificación de ERC | Tres regresiones logísticas; el modelo final usa hemoglobina, creatinina y glucosa (AUC en prueba 0,980) |
| 2.4 | Estabilidad de los coeficientes | Bootstrap percentil y BCa, B = 10.000 |
| 2.5 | Supuestos del modelo final | VIF, Box-Tidwell, distancia de Cook y residuos de devianza |
| 3 | Impacto de la imputación | El mismo modelo con los tres tratamientos, evaluado en un conjunto común sin valores imputados |

## Entregas

| Evaluación | Fecha | Estado |
|---|---|---|
| Formativa 1 — Análisis exploratorio e inferencial (práctica) | 28-11-2026 | Entregada |
| Sumativa 1 — Análisis exploratorio e inferencial | 02-12-2026 | Entregada |
| Sumativa 2 — Validación, simulación y métodos de remuestreo | 09-12-2026 | Entregada |
| Sumativa 3 — Modelamiento predictivo integrado | 16-12-2026 | Entrega final |
