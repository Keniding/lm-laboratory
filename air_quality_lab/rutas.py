"""
Resolucion de rutas relativas al directorio raiz del repositorio.

Sirve para que los scripts encuentren `0_datos_compartidos/` sin depender
del directorio de trabajo actual (CWD).
"""

from __future__ import annotations

from pathlib import Path


def raiz_repositorio() -> Path:
    """
    Devuelve la carpeta raiz del proyecto (donde esta `requirements.txt`).

    Asume que este modulo vive en `air_quality_lab/rutas.py`.
    """
    return Path(__file__).resolve().parent.parent


def csv_muestra_calidad_aire() -> Path:
    """Ruta al CSV de ejemplo incluido en el repositorio."""
    return raiz_repositorio() / "0_datos_compartidos" / "air_quality_sample.csv"


def carpeta_artifacts() -> Path:
    """Carpeta donde se guardan arrays procesados y modelos entrenados."""
    p = raiz_repositorio() / "artifacts"
    p.mkdir(parents=True, exist_ok=True)
    return p
