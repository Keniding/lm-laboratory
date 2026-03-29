# Notebooks complementarios (Jupyter)

## Proposito

Algunos estudiantes prefieren celdas interactivas. Pueden copiar los bloques de
los scripts numerados (`1_1_01_...py`, etc.) a un notebook local y ejecutarlos
paso a paso.

## Configuracion

Con el entorno virtual activado:

```text
pip install -r requirements.txt
python -m ipykernel install --user --name=air-quality-lab
jupyter notebook
```

## Recomendacion

Mantener el codigo fuente en archivos `.py` versionados; usar el notebook como
laboratorio temporal y exportar el informe final a HTML o PDF segun las normas
del curso.
