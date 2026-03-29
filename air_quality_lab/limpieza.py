"""
Funciones de limpieza de datos tabulares para series de calidad del aire.

Estas funciones estan documentadas para uso pedagogico: los estudiantes
pueden comparar con los scripts numerados de la sesion 2.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def cargar_csv(ruta_csv: str | Path) -> pd.DataFrame:
    """
    Carga un CSV de calidad del aire y parsea la columna de fecha si existe.

    Parametros
    ----------
    ruta_csv:
        Ruta al archivo CSV (UTF-8).

    Retorna
    -------
    DataFrame con al menos columnas numericas para modelado posterior.
    """
    df = pd.read_csv(ruta_csv)
    if "fecha" in df.columns:
        df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    return df


def eliminar_duplicados(df: pd.DataFrame) -> pd.DataFrame:
    """Elimina filas completamente duplicadas (mismo valor en todas las columnas)."""
    return df.drop_duplicates().reset_index(drop=True)


def imputar_numericos_mediana(df: pd.DataFrame, columnas: list[str]) -> pd.DataFrame:
    """
    Rellena valores faltantes en columnas numericas con la mediana de cada columna.

    La mediana es robusta a valores extremos frente a la media.
    """
    salida = df.copy()
    for col in columnas:
        if col in salida.columns:
            med = salida[col].median()
            salida[col] = salida[col].fillna(med)
    return salida
