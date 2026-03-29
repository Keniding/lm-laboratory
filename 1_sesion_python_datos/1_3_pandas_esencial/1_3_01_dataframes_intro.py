"""
1_3_01_dataframes_intro.py
==========================

Lectura de CSV y exploracion minima con pandas.
Requiere haber generado `0_datos_compartidos/air_quality_sample.csv`.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Permite importar el paquete air_quality_lab desde la raiz del repo
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from air_quality_lab import limpieza, rutas


def main() -> None:
    ruta = rutas.csv_muestra_calidad_aire()
    if not ruta.is_file():
        print("Falta el CSV. Ejecute: python 0_datos_compartidos/1_1_generar_muestra_calidad_aire.py")
        raise SystemExit(1)

    df = limpieza.cargar_csv(ruta)
    print("Primeras filas:")
    print(df.head(3))
    print("\nInfo:")
    df.info()
    print("\nEstadisticas numericas:")
    print(df.describe())

    # Filtro: filas con PM2.5 por encima de un umbral (ignora NaN en comparacion)
    umbral = 15.0
    altos = df[df["PM2.5"] > umbral]
    print(f"\nFilas con PM2.5 > {umbral}: {len(altos)}")


if __name__ == "__main__":
    main()
