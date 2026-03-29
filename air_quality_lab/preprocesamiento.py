"""
Pipeline de preprocesamiento para regresion de PM2.5 con el CSV de ejemplo.

Centraliza la logica usada en los scripts de la sesion 2 y el entrenamiento
de la sesion 3 para garantizar consistencia.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from air_quality_lab import features, limpieza


COLUMNAS_X = ["PM10", "NO2", "CO", "O3", "temp", "humedad"]
OBJETIVO = "PM2.5"


def construir_dataframe_modelado(ruta_csv: str | Path) -> pd.DataFrame:
    """
    Carga CSV, elimina duplicados, imputa numericos y anade columnas derivadas.
    """
    df = limpieza.cargar_csv(ruta_csv)
    df = limpieza.eliminar_duplicados(df)
    df = limpieza.imputar_numericos_mediana(df, COLUMNAS_X + [OBJETIVO])
    df = features.agregar_partes_temporales_desde_fecha(df)
    df = features.agregar_hora_desde_timestamp(df)
    df = features.columna_categoria_pm25(df)
    return df


def dataframe_a_matrices(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """
    Selecciona X e y; elimina filas con objetivo faltante (no se puede entrenar sin y).
    """
    data = df.dropna(subset=[OBJETIVO]).copy()
    X = data[COLUMNAS_X]
    y = data[OBJETIVO]
    return X, y


def split_y_escalar(
    X: pd.DataFrame,
    y: pd.Series,
    test_size: float = 0.2,
    random_state: int = 42,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, StandardScaler]:
    """
    Divide train/test y escala X con StandardScaler ajustado solo al entrenamiento.

    Retorna arrays NumPy y el escalador (para transformar datos nuevos).
    """
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s = scaler.transform(X_test)
    return X_train_s, X_test_s, y_train.to_numpy(), y_test.to_numpy(), scaler


def guardar_arrays(
    ruta_dir: Path,
    X_train: np.ndarray,
    X_test: np.ndarray,
    y_train: np.ndarray,
    y_test: np.ndarray,
) -> None:
    """Guarda arrays `.npy` para la sesion 3."""
    ruta_dir.mkdir(parents=True, exist_ok=True)
    np.save(ruta_dir / "X_train.npy", X_train)
    np.save(ruta_dir / "X_test.npy", X_test)
    np.save(ruta_dir / "y_train.npy", y_train)
    np.save(ruta_dir / "y_test.npy", y_test)
