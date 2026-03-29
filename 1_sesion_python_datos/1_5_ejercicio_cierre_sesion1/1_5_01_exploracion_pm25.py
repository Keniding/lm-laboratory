"""
1_5_01_exploracion_pm25.py
==========================

Mini-ejercicio de cierre de la sesion 1: exploracion basica de calidad del aire.
Equivalente al fragmento del roadmap, adaptado a rutas del repositorio.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import matplotlib

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

if os.environ.get("MPLBACKEND") is None and os.environ.get("DISPLAY", "") == "":
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

from air_quality_lab import rutas


def main() -> None:
    csv_path = rutas.csv_muestra_calidad_aire()
    if not csv_path.is_file():
        print("Falta air_quality_sample.csv. Ejecute el generador en 0_datos_compartidos/")
        raise SystemExit(1)

    df = pd.read_csv(csv_path)
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    print(df.describe())

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df["fecha"], df["PM2.5"], color="red", linewidth=1)
    ax.set_title("Niveles de PM2.5 en el tiempo")
    ax.set_xlabel("Fecha")
    ax.set_ylabel("PM2.5 (ug/m3)")
    fig.autofmt_xdate()

    out = rutas.carpeta_artifacts() / "figuras"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "1_5_pm25_serie.png", dpi=120, bbox_inches="tight")
    plt.close(fig)
    print(f"Grafico guardado en: {out / '1_5_pm25_serie.png'}")


if __name__ == "__main__":
    main()
