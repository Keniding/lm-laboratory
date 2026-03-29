"""
2_5_01_train_test_y_standard_scaler.py
======================================

Divide datos y aplica StandardScaler (fit en train, transform en test).
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from air_quality_lab import preprocesamiento, rutas


def main() -> None:
    df = preprocesamiento.construir_dataframe_modelado(rutas.csv_muestra_calidad_aire())
    X, y = preprocesamiento.dataframe_a_matrices(df)
    X_train, X_test, y_train, y_test, scaler = preprocesamiento.split_y_escalar(X, y)
    print("Shapes:")
    print("  X_train", X_train.shape, "X_test", X_test.shape)
    print("  y_train", y_train.shape, "y_test", y_test.shape)
    print("Media de la primera caracteristica en train (deberia ser ~0):", round(X_train[:, 0].mean(), 6))


if __name__ == "__main__":
    main()
