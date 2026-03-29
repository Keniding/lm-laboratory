"""
Construccion y entrenamiento de un modelo Keras para regresion de PM2.5.

Separado de los scripts de la sesion 3 para poder importar y probar.
"""

from __future__ import annotations

import os
from typing import Any

import numpy as np
from tensorflow import keras
from tensorflow.keras import layers


def construir_modelo_mlp(num_features: int, unidades: tuple[int, ...] = (64, 32, 16)) -> keras.Model:
    """
    Red neuronal feedforward (MLP) para predecir un valor continuo (PM2.5).

    Parametros
    ----------
    num_features:
        Numero de columnas de entrada (variables explicativas).
    unidades:
        Neuronas por capa oculta antes de la capa de salida lineal.
    """
    capas_lista: list[Any] = [layers.Input(shape=(num_features,))]
    for u in unidades:
        capas_lista.append(layers.Dense(u, activation="relu"))
    capas_lista.append(layers.Dense(1))
    modelo = keras.Sequential(capas_lista)
    modelo.compile(optimizer="adam", loss="mse", metrics=["mae"])
    return modelo


def entrenar_con_early_stopping(
    modelo: keras.Model,
    X_train: np.ndarray,
    y_train: np.ndarray,
    epochs: int = 100,
    batch_size: int = 32,
    validation_split: float = 0.2,
    patience: int = 10,
) -> keras.callbacks.History:
    """
    Entrena el modelo con validacion interna y parada temprana.

    Si la variable de entorno `AIR_LAB_QUICK` es "1", reduce epochs para pruebas rapidas.
    """
    quick = os.environ.get("AIR_LAB_QUICK", "0") == "1"
    ep = min(epochs, 8) if quick else epochs
    cb = keras.callbacks.EarlyStopping(monitor="val_loss", patience=patience, restore_best_weights=True)
    return modelo.fit(
        X_train,
        y_train,
        epochs=ep,
        batch_size=batch_size,
        validation_split=validation_split,
        callbacks=[cb],
        verbose=1 if not quick else 0,
    )
