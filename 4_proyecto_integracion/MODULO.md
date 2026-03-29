# Proyecto integrador

## Objetivo

Encadenar todas las sesiones en un unico flujo reproducible: generar datos de
ejemplo, preprocesar y entrenar el modelo con una corrida corta de validacion.

## Archivo

| Archivo | Contenido |
| --- | --- |
| `4_1_flujo_end_to_end.py` | Ejecuta scripts clave en orden con `AIR_LAB_QUICK=1` |

## Uso

Desde la raiz del repositorio:

```text
python 4_proyecto_integracion/4_1_flujo_end_to_end.py
```

Este script sobrescribe `air_quality_sample.csv` y los contenidos de `artifacts/`.
