"""
4_1_flujo_end_to_end.py
=======================

Orquesta el pipeline completo para verificar que el repositorio es coherente.

1) Regenera el CSV sintetico.
2) Ejecuta el preprocesamiento de la sesion 2 (arrays + escalador).
3) Entrena el modelo Keras con pocos epochs (variable AIR_LAB_QUICK=1).
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


def main() -> None:
    repo = Path(__file__).resolve().parents[1]
    py = sys.executable
    env = os.environ.copy()
    env["AIR_LAB_QUICK"] = "1"
    env.setdefault("MPLBACKEND", "Agg")

    pasos: list[tuple[str, Path]] = [
        ("Generar CSV de ejemplo", repo / "0_datos_compartidos" / "1_1_generar_muestra_calidad_aire.py"),
        ("Preprocesamiento sesion 2", repo / "2_sesion_eda_preprocesamiento" / "2_6_ejercicio_cierre_sesion2" / "2_6_01_pipeline_preprocesamiento_completo.py"),
        ("Entrenamiento sesion 3", repo / "3_sesion_tensorflow_keras" / "3_3_entrenamiento_y_evaluacion" / "3_3_01_entrenar_evaluar_guardar.py"),
    ]

    for titulo, script in pasos:
        print(f"\n--- {titulo} ---\n")
        subprocess.check_call([py, str(script)], cwd=str(repo), env=env)

    print("\nFlujo end-to-end completado sin errores.")


if __name__ == "__main__":
    main()
