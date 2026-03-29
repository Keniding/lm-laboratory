"""
2_6_01_pipeline_preprocesamiento_completo.py
===========================================

Replica el mini-ejercicio del roadmap: correlaciones, split y preparacion de X/y.
Ademas persiste arrays y el escalador para entrenar la red neuronal en la sesion 3.
"""

from __future__ import annotations

import sys
from pathlib import Path

import joblib

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from air_quality_lab import preprocesamiento, rutas


def main() -> None:
    ruta_csv = rutas.csv_muestra_calidad_aire()
    df = preprocesamiento.construir_dataframe_modelado(ruta_csv)
    X, y = preprocesamiento.dataframe_a_matrices(df)
    X_train, X_test, y_train, y_test, scaler = preprocesamiento.split_y_escalar(X, y)

    out = rutas.carpeta_artifacts() / "preprocesamiento"
    preprocesamiento.guardar_arrays(out, X_train, X_test, y_train, y_test)
    joblib.dump(scaler, out / "standard_scaler.joblib")
    print("Archivos escritos en:", out)


if __name__ == "__main__":
    main()
