"""
ejecutar_pruebas_repo.py
========================

Ejecuta en cadena los scripts principales del laboratorio para comprobar que el
entorno local esta correctamente configurado.

Uso (desde la raiz del repositorio):

  set AIR_LAB_QUICK=1
  python scripts/ejecutar_pruebas_repo.py

En PowerShell:

  $env:AIR_LAB_QUICK="1"
  python scripts/ejecutar_pruebas_repo.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


def ejecutar(ruta_script: Path, repo: Path) -> None:
    print(f"\n>> {ruta_script.relative_to(repo)}")
    subprocess.check_call([sys.executable, str(ruta_script)], cwd=str(repo), env=os.environ.copy())


def main() -> None:
    repo = Path(__file__).resolve().parents[1]
    os.environ.setdefault("MPLBACKEND", "Agg")
    os.environ.setdefault("AIR_LAB_QUICK", "1")

    scripts_run = [
        repo / "0_datos_compartidos" / "1_1_generar_muestra_calidad_aire.py",
        repo / "1_sesion_python_datos" / "1_1_fundamentos_python" / "1_1_01_variables_y_tipos.py",
        repo / "1_sesion_python_datos" / "1_1_fundamentos_python" / "1_1_02_control_de_flujo.py",
        repo / "1_sesion_python_datos" / "1_1_fundamentos_python" / "1_1_03_funciones_basicas.py",
        repo / "1_sesion_python_datos" / "1_2_numpy_esencial" / "1_2_01_arrays_y_estadisticas.py",
        repo / "1_sesion_python_datos" / "1_3_pandas_esencial" / "1_3_01_dataframes_intro.py",
        repo / "1_sesion_python_datos" / "1_4_matplotlib_basico" / "1_4_01_graficos_intro.py",
        repo / "1_sesion_python_datos" / "1_5_ejercicio_cierre_sesion1" / "1_5_01_exploracion_pm25.py",
        repo / "2_sesion_eda_preprocesamiento" / "2_1_kaggle_y_fuentes" / "2_1_01_instrucciones_descarga_kaggle.py",
        repo / "2_sesion_eda_preprocesamiento" / "2_2_limpieza_datos" / "2_2_01_demostracion_limpieza.py",
        repo / "2_sesion_eda_preprocesamiento" / "2_3_feature_engineering" / "2_3_01_caracteristicas_temporales.py",
        repo / "2_sesion_eda_preprocesamiento" / "2_4_visualizacion_eda" / "2_4_01_eda_correlaciones_y_distribuciones.py",
        repo / "2_sesion_eda_preprocesamiento" / "2_5_split_y_escalado" / "2_5_01_train_test_y_standard_scaler.py",
        repo / "2_sesion_eda_preprocesamiento" / "2_6_ejercicio_cierre_sesion2" / "2_6_01_pipeline_preprocesamiento_completo.py",
        repo / "3_sesion_tensorflow_keras" / "3_1_introduccion_ml" / "3_1_01_conceptos_basicos_ml.py",
        repo / "3_sesion_tensorflow_keras" / "3_2_arquitectura_keras" / "3_2_01_definir_modelo_y_resumen.py",
        repo / "3_sesion_tensorflow_keras" / "3_3_entrenamiento_y_evaluacion" / "3_3_01_entrenar_evaluar_guardar.py",
    ]

    for s in scripts_run:
        if not s.is_file():
            raise FileNotFoundError(s)
        ejecutar(s, repo)

    print("\nTodas las pruebas terminaron correctamente.")


if __name__ == "__main__":
    main()
