"""
3_2_01_definir_modelo_y_resumen.py
==================================

Construye la red neuronal pedagogica y muestra el resumen de capas/parametros.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from air_quality_lab import modelo_keras, preprocesamiento


def main() -> None:
    n_features = len(preprocesamiento.COLUMNAS_X)
    modelo = modelo_keras.construir_modelo_mlp(n_features)
    modelo.summary()


if __name__ == "__main__":
    main()
