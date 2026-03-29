# Sesion 3: Modelado con TensorFlow y Keras

## Duracion orientativa

4 horas.

## Resultado esperado

Modelo de regresion entrenado para predecir PM2.5, metricas en test, curvas de
aprendizaje y archivo de modelo persistido.

## Carpetas

1. `3_1_introduccion_ml` — regresion vs clasificacion, rol de capas densas
2. `3_2_arquitectura_keras` — `Sequential`, funciones de activacion, `compile`
3. `3_3_entrenamiento_y_evaluacion` — `fit`, callbacks, MAE/RMSE/R2, guardado

## Entregable final sugerido

- `artifacts/modelos/modelo_calidad_aire.h5`
- Graficos de perdida en `artifacts/figuras/`
- Informe en Markdown con interpretacion de metricas

## Variable de entorno para pruebas rapidas

```text
set AIR_LAB_QUICK=1
python 3_sesion_tensorflow_keras/...
```

Reduce epocas en el entrenamiento para validar el pipeline en pocos segundos.
