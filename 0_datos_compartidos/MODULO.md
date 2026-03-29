# Datos compartidos

## Contenido

| Archivo | Descripcion |
| --- | --- |
| `air_quality_sample.csv` | Dataset sintetico de ejemplo (serie horaria) |
| `1_1_generar_muestra_calidad_aire.py` | Script que regenera el CSV con semilla fija |

## Columnas del CSV

- `fecha`: dia (sin hora) para graficos simples de serie.
- `timestamp`: marca temporal completa para extraer `hora`.
- `PM2.5`, `PM10`, `NO2`, `CO`, `O3`: contaminantes y compuestos (valores illustrativos).
- `temp`, `humedad`: variables meteorologicas.

Incluye valores faltantes y filas duplicadas a proposito para practicar limpieza
en la sesion 2.

## Regenerar datos

```text
python 0_datos_compartidos/1_1_generar_muestra_calidad_aire.py
```

## Datos reales (Kaggle)

Para tareas entre sesiones, los estudiantes pueden buscar en Kaggle:

- Air Quality UCI
- Beijing PM2.5
- Air Quality Data in India

La API de Kaggle requiere credenciales (`kaggle.json`); el modulo 2 incluye
documentacion sin exponer secretos.
