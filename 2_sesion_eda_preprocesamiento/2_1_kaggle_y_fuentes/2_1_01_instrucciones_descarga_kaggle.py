"""
2_1_01_instrucciones_descarga_kaggle.py
=======================================

Script ejecutable que documenta en consola los pasos para usar la API de Kaggle.
No realiza descargas: evita fallos en entornos sin credenciales.
"""

from __future__ import annotations


def main() -> None:
    lineas = [
        "Checklist API Kaggle (resumen):",
        "1) Instalar: pip install kaggle",
        "2) Colocar kaggle.json en la carpeta de usuario .kaggle (no subir a git).",
        "3) Descargar: kaggle datasets download -d <owner>/<slug>",
        "4) Descomprimir el ZIP en una carpeta data/ local (ignorada por git si se desea).",
        "5) Ajustar read_csv en los scripts con la ruta real del archivo.",
        "",
        "Datasets sugeridos (buscar en Kaggle): Air Quality UCI, Beijing PM2.5, India air quality.",
        "Dataset del repo para practica offline: 0_datos_compartidos/air_quality_sample.csv",
    ]
    print("\n".join(lineas))


if __name__ == "__main__":
    main()
