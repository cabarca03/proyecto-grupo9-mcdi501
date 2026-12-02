# Proyecto Grupo 9 — MCDI501

Análisis exploratorio e inferencial de la enfermedad renal crónica (ERC) a partir del conjunto *Chronic Kidney Disease* del UCI Machine Learning Repository. La pregunta que orienta el trabajo es si exámenes simples y de bajo costo, disponibles en la atención primaria, permiten decidir qué pacientes conviene derivar a nefrología.

Proyecto del curso *Estadística Computacional para la Toma de Decisiones* (MCDI501), Magíster en Ciencia de Datos e Inteligencia Artificial, Universidad Andrés Bello. Docente: Jean Paul Maidana González.

## Integrantes

- Christian Abarca Araya (@cabarca03)
- Vicente Agosin Orellana (@VicenteAO-1)
- Daniel Valdivia Tapia (@Daniel-Val01)

## Datos

- **Fuente:** Rubini, L., Soundarapandian, P. y Eswaran, P. (2015). *Chronic Kidney Disease* [conjunto de datos]. UCI Machine Learning Repository. https://doi.org/10.24432/C5G020
- **Tamaño:** 400 pacientes, 24 variables explicativas y una variable objetivo (`class`: `ckd` / `notckd`).
- **Obtención:** el notebook descarga los datos directamente con la librería `ucimlrepo` (`fetch_ucirepo(id=336)`), por lo que no se guarda ningún archivo de datos en el repositorio.

## Cómo reproducir el análisis

**Versión de Python:** 3.14 (el análisis se ejecutó con Python 3.14.6).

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

4. Abrir el notebook, seleccionar el kernel `.venv` y ejecutar **Run All**.

El análisis no usa procedimientos aleatorios, por lo que los resultados son idénticos en cada ejecución.

## Estructura del repositorio

| Archivo | Contenido |
|---|---|
| `sumativa1_ckd.ipynb` | Notebook de la Sumativa 1: preparación de datos, estadística descriptiva, intervalos de confianza, pruebas de hipótesis y relaciones entre variables. |
| `Informe_Formativa1_CKD.docx` / `.pdf` | Informe de la Formativa 1. |
| `.gitignore` | Archivos que Git no sube (entorno virtual, temporales). |
| `requirements.txt` | Librerías y versiones usadas. |
| `README.md` | Este documento. |

## Entregas

| Evaluación | Fecha | Estado |
|---|---|---|
| Formativa 1 — Análisis exploratorio e inferencial (práctica) | 28-11-2026 | Entregada |
| Sumativa 1 — Análisis exploratorio e inferencial | 02-12-2026 | En desarrollo |
