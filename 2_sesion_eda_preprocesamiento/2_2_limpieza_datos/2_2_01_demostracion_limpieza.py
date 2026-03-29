"""
2_2_01_demostracion_limpieza.py
==============================

Muestra el efecto de eliminar duplicados e imputar valores faltantes.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from air_quality_lab import limpieza, rutas


def main() -> None:
    ruta = rutas.csv_muestra_calidad_aire()
    if not ruta.is_file():
        raise SystemExit("Falta el CSV de ejemplo. Genere datos en 0_datos_compartidos/")

    df = limpieza.cargar_csv(ruta)
    print("Filas iniciales:", len(df))
    print("NaN por columna (extracto):")
    print(df.isna().sum().head(10))

    df2 = limpieza.eliminar_duplicados(df)
    print("Tras drop_duplicates:", len(df2))

    cols = ["PM2.5", "PM10", "NO2", "CO", "O3", "temp", "humedad"]
    df3 = limpieza.imputar_numericos_mediana(df2, cols)
    print("NaN tras imputacion (deberia ser 0 en columnas imputadas):")
    print(df3[cols].isna().sum())


if __name__ == "__main__":
    main()
