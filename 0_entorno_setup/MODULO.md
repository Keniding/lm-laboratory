# Modulo 0: Entorno local (equivalente pedagogico a Google Colab)

## Objetivo

Configurar Python y las dependencias en la maquina del estudiante para ejecutar
todo el repositorio sin depender de la nube. Colab y el entorno local son
similares en esencia: interpretan celdas o archivos `.py`, tienen el mismo
lenguaje y las mismas librerias.

## Requisitos

- Python 3.10, 3.11 o 3.12 (64 bits en Windows).
- `pip` actualizado.

## Pasos recomendados (Windows PowerShell)

Desde la carpeta raiz del proyecto:

```text
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -r requirements.txt
```

## Verificacion rapida

```text
python -c "import pandas, numpy, matplotlib, sklearn, tensorflow as tf; print(tf.__version__)"
```

## Jupyter (opcional)

Si desean notebooks locales:

```text
python -m ipykernel install --user --name=air-quality-lab --display-name "Air Quality Lab"
jupyter notebook
```

## Notas para docentes

- TensorFlow en Windows puede tardar en instalarse la primera vez.
- Si un equipo tiene GPU NVIDIA, TensorFlow puede usarla automaticamente con
  drivers actualizados; no es obligatorio para este curso.
