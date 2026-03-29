"""
Genera el archivo `air_quality_sample.csv` con datos sinteticos pero coherentes.

Ejecutar desde la raiz del repositorio:
  python 0_datos_compartidos/1_1_generar_muestra_calidad_aire.py

No requiere red: sirve para que los estudiantes practiquen sin descargar Kaggle.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

RNG = np.random.default_rng(42)


def main() -> None:
    raiz = Path(__file__).resolve().parent
    n = 200
    base = pd.date_range("2024-01-01", periods=n, freq="h", tz=None)
    temp = 15 + 8 * np.sin(np.linspace(0, 4 * np.pi, n)) + RNG.normal(0, 1.5, n)
    humedad = np.clip(40 + 20 * np.cos(np.linspace(0, 3 * np.pi, n)) + RNG.normal(0, 5, n), 10, 95)
    pm25 = np.clip(8 + 0.4 * temp + RNG.normal(0, 6, n), 0.5, None)
    pm10 = pm25 * 1.4 + RNG.normal(0, 4, n)
    no2 = np.clip(15 + 0.2 * pm25 + RNG.normal(0, 5, n), 0, None)
    co = np.clip(0.3 + 0.002 * pm25 + RNG.normal(0, 0.05, n), 0.05, None)
    o3 = np.clip(25 + 0.15 * temp - 0.1 * pm25 + RNG.normal(0, 6, n), 0, None)

    # Introducir algunos NaN de forma controlada (pedagogia de limpieza)
    pm25[::37] = np.nan
    humedad[::53] = np.nan

    df = pd.DataFrame(
        {
            "fecha": base.normalize(),
            "timestamp": base,
            "PM2.5": pm25,
            "PM10": pm10,
            "NO2": no2,
            "CO": co,
            "O3": o3,
            "temp": temp,
            "humedad": humedad,
        }
    )
    # Duplicar algunas filas para practicar drop_duplicates
    df = pd.concat([df, df.iloc[:3]], ignore_index=True)
    salida = raiz / "air_quality_sample.csv"
    df.to_csv(salida, index=False)
    print(f"Archivo escrito: {salida}")


if __name__ == "__main__":
    main()
