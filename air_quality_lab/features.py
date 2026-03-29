"""
Ingenieria de caracteristicas minima para el dataset de ejemplo.

Incluye extraccion temporal y una categoria simple de calidad (AQI aproximado).
"""

from __future__ import annotations

import pandas as pd


def agregar_partes_temporales_desde_fecha(df: pd.DataFrame) -> pd.DataFrame:
    """
    Si existe la columna `fecha`, crea anio, mes, dia y dia_semana.
    """
    salida = df.copy()
    if "fecha" not in salida.columns:
        return salida
    salida["anio"] = salida["fecha"].dt.year
    salida["mes"] = salida["fecha"].dt.month
    salida["dia"] = salida["fecha"].dt.day
    salida["dia_semana"] = salida["fecha"].dt.dayofweek
    return salida


def agregar_hora_desde_timestamp(df: pd.DataFrame) -> pd.DataFrame:
    """
    Si existe `timestamp`, crea la columna entera `hora` (0-23).
    """
    salida = df.copy()
    if "timestamp" not in salida.columns:
        return salida
    salida["hora"] = salida["timestamp"].dt.hour
    return salida


def categoria_pm25(pm25: float) -> str:
    """
    Etiqueta pedagogica (simplificada) segun umbral aproximado de PM2.5 (ug/m3).

    Nota: los umbreles reales de AQI dependen de la normativa del pais.
    """
    if pd.isna(pm25):
        return "desconocido"
    if pm25 <= 12:
        return "bueno"
    if pm25 <= 35:
        return "moderado"
    if pm25 <= 55:
        return "insalubre_grupos_sensibles"
    return "insalubre"


def columna_categoria_pm25(df: pd.DataFrame) -> pd.DataFrame:
    """Anade columna `categoria_pm25` a partir de la columna PM2.5."""
    salida = df.copy()
    if "PM2.5" not in salida.columns:
        return salida
    salida["categoria_pm25"] = salida["PM2.5"].apply(categoria_pm25)
    return salida
