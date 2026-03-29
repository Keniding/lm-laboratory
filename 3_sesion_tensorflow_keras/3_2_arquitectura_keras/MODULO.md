# 3.2 Arquitectura en Keras

## Temas

- Modelo `Sequential` como lista ordenada de capas
- Capas `Dense` con `activation="relu"` en ocultas y salida lineal para regresion
- `compile` con `optimizer`, `loss`, `metrics`
- `model.summary()` para contar parametros

## Archivo

| Archivo | Contenido |
| --- | --- |
| `3_2_01_definir_modelo_y_resumen.py` | Crea la MLP y muestra el resumen textual |

## Prerrequisito

Haber ejecutado el pipeline de la sesion 2 para conocer el numero de columnas
de entrada (features). El script usa el mismo valor que `preprocesamiento.COLUMNAS_X`.

## Ejecucion

```text
python 3_sesion_tensorflow_keras/3_2_arquitectura_keras/3_2_01_definir_modelo_y_resumen.py
```
