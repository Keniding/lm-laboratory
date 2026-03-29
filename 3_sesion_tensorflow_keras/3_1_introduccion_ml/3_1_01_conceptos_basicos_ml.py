"""
3_1_01_conceptos_basicos_ml.py
==============================

Resumen textual de conceptos para alinear el vocabulario antes de Keras.
"""

from __future__ import annotations


def main() -> None:
    texto = """
    Regresion: el objetivo es numerico continuo (ej. PM2.5).
    Clasificacion: el objetivo es una etiqueta (ej. bueno / moderado / malo).

    Conjuntos: entrenamiento para ajustar parametros; prueba para estimar generalizacion.
    Sobreajuste: el modelo memoriza el entrenamiento y empeora en datos nuevos.

    Red neuronal (MLP): capas Dense aplican y = activacion(W x + b).
    Activacion ReLU: introduce no linealidad y ayuda a combinar patrones.

    Metricas tipicas de regresion: MAE (error absoluto medio), RMSE (raiz de MSE), R2.
    """
    print(texto.strip())


if __name__ == "__main__":
    main()
