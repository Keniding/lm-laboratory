"""
2_3_01_caracteristicas_temporales.py
===================================

Anade columnas derivadas para capturar patrones temporales y categorias.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from air_quality_lab import preprocesamiento, rutas


def main() -> None:
    ruta = rutas.csv_muestra_calidad_aire()
    df = preprocesamiento.construir_dataframe_modelado(ruta)
    print(df[["fecha", "hora", "categoria_pm25", "PM2.5"]].head(10))


if __name__ == "__main__":
    main()
