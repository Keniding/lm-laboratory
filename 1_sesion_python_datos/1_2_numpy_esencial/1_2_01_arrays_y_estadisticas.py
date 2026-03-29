"""
1_2_01_arrays_y_estadisticas.py
==============================

Introduccion a NumPy: vectores, matrices pequenas y estadisticas.
"""

from __future__ import annotations

import numpy as np


def main() -> None:
    # Vector de mediciones simuladas (ug/m3)
    pm25 = np.array([12.0, 18.5, np.nan, 22.0, 9.0], dtype=np.float64)
    print("Array PM2.5:", pm25)

    # Operaciones vectorizadas aplican la funcion a cada elemento (o eje).
    print("Doble (ejemplo vectorizado):", pm25 * 2)

    # Estadisticas ignorando NaN con nanmean/nanstd
    print("Media (ignora NaN):", np.nanmean(pm25))
    print("Desviacion (ignora NaN):", np.nanstd(pm25))
    print("Maximo:", np.nanmax(pm25))

    # Matriz: filas como dias, columnas como [PM2.5, PM10]
    datos = np.array([[18.0, 30.0], [22.0, 35.0], [15.0, 28.0]])
    print("Forma (shape):", datos.shape)
    print("Media por columna (eje 0):", np.mean(datos, axis=0))


if __name__ == "__main__":
    main()
