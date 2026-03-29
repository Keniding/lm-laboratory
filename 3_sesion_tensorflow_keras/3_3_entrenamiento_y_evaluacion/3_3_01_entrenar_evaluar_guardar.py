"""
3_3_01_entrenar_evaluar_guardar.py
=================================

Entrena una red neuronal para predecir PM2.5, evalua en test y guarda el modelo.

Pasos:
1) Cargar arrays generados en la sesion 2 desde `artifacts/preprocesamiento/`.
2) Definir y compilar el modelo Keras (ver `air_quality_lab.modelo_keras`).
3) Entrenar con validacion interna y EarlyStopping.
4) Graficar curvas de perdida.
5) Calcular MAE, RMSE y R2 en el conjunto de prueba.
6) Guardar el modelo en `artifacts/modelos/modelo_calidad_aire.h5`.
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
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from tensorflow import keras

from air_quality_lab import modelo_keras, rutas


def cargar_arrays() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    base = rutas.carpeta_artifacts() / "preprocesamiento"
    req = [base / "X_train.npy", base / "X_test.npy", base / "y_train.npy", base / "y_test.npy"]
    for r in req:
        if not r.is_file():
            raise FileNotFoundError(
                f"Falta {r}. Ejecute primero 2_6_01_pipeline_preprocesamiento_completo.py"
            )
    X_train = np.load(req[0])
    X_test = np.load(req[1])
    y_train = np.load(req[2])
    y_test = np.load(req[3])
    return X_train, X_test, y_train, y_test


def main() -> None:
    X_train, X_test, y_train, y_test = cargar_arrays()
    n_features = X_train.shape[1]

    modelo = modelo_keras.construir_modelo_mlp(n_features)
    historial = modelo_keras.entrenar_con_early_stopping(
        modelo,
        X_train,
        y_train,
        epochs=100,
        batch_size=32,
        validation_split=0.2,
        patience=10,
    )

    fig_dir = rutas.carpeta_artifacts() / "figuras"
    fig_dir.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(historial.history["loss"], label="Train Loss")
    ax.plot(historial.history["val_loss"], label="Val Loss")
    ax.set_title("Curva de aprendizaje (MSE)")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("Loss")
    ax.legend()
    fig.savefig(fig_dir / "3_3_learning_curves.png", dpi=120, bbox_inches="tight")
    plt.close(fig)

    y_pred = modelo.predict(X_test, verbose=0).reshape(-1)
    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = float(np.sqrt(mse))
    r2 = r2_score(y_test, y_pred)
    print("MAE:", round(float(mae), 4))
    print("RMSE:", round(float(rmse), 4))
    print("R2:", round(float(r2), 4))

    model_dir = rutas.carpeta_artifacts() / "modelos"
    model_dir.mkdir(parents=True, exist_ok=True)
    ruta_h5 = model_dir / "modelo_calidad_aire.h5"
    ruta_keras = model_dir / "modelo_calidad_aire.keras"
    ruta_guardado: Path
    try:
        modelo.save(ruta_h5)
        print("Modelo guardado (HDF5):", ruta_h5)
    except OSError:
        print("No se pudo escribir .h5 (instale h5py).")

    modelo.save(ruta_keras)
    print("Modelo guardado (formato nativo Keras 3):", ruta_keras)

    # Keras 3 puede fallar al recompilar metricas desde HDF5; se valida con .keras o compile=False.
    _ = keras.models.load_model(ruta_keras)
    if ruta_h5.is_file():
        _ = keras.models.load_model(ruta_h5, compile=False)
    print("Verificacion de carga del modelo: OK")


if __name__ == "__main__":
    main()
