"""Descarga el dataset Chronic Kidney Disease (UCI, id 336) y lo guarda sin modificar.

Uso (desde la carpeta del repositorio, con el entorno .venv activo):
    python descargar_datos.py

Genera data/ckd_raw.csv (400 filas, 24 variables + class) y data/ckd_raw.sha256.
La limpieza se hace en los cuadernos, no aquí, para dejar la base original versionada.
"""
import hashlib
from pathlib import Path

import pandas as pd
from ucimlrepo import fetch_ucirepo

carpeta = Path(__file__).parent / "data"
carpeta.mkdir(exist_ok=True)

ckd = fetch_ucirepo(id=336)
df = pd.concat([ckd.data.features, ckd.data.targets], axis=1)

ruta = carpeta / "ckd_raw.csv"
df.to_csv(ruta, index=False, encoding="utf-8")

huella = hashlib.sha256(ruta.read_bytes()).hexdigest()
(carpeta / "ckd_raw.sha256").write_text(f"{huella}  ckd_raw.csv\n", encoding="utf-8")

print("Filas y columnas:", df.shape)
print("Guardado en:", ruta)
print("SHA-256:", huella)
