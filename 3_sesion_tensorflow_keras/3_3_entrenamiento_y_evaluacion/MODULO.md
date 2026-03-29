# 3.3 Entrenamiento, evaluacion y persistencia

## Temas

- `model.fit` con `epochs`, `batch_size`, `validation_split`
- `EarlyStopping` para detener cuando la perdida de validacion deja de mejorar
- Curvas `loss` vs `val_loss`
- Metricas externas con scikit-learn: MAE, RMSE, R2
- `model.save` en HDF5 (`.h5`, requiere `h5py`) y en formato nativo Keras 3 (`.keras`)
- Si cargan un `.h5` antiguo con Keras 3 y falla la recompilacion automatica, usar
  `keras.models.load_model(ruta, compile=False)` y volver a llamar a `compile`

## Archivo principal

| Archivo | Contenido |
| --- | --- |
| `3_3_01_entrenar_evaluar_guardar.py` | Entrena, grafica, evalua y guarda el modelo |

## Prerrequisitos

Ejecutar antes:

```text
python 2_sesion_eda_preprocesamiento/2_6_ejercicio_cierre_sesion2/2_6_01_pipeline_preprocesamiento_completo.py
```

## Ejecucion

```text
python 3_sesion_tensorflow_keras/3_3_entrenamiento_y_evaluacion/3_3_01_entrenar_evaluar_guardar.py
```

Para una corrida corta de validacion:

```text
set AIR_LAB_QUICK=1
python 3_sesion_tensorflow_keras/3_3_entrenamiento_y_evaluacion/3_3_01_entrenar_evaluar_guardar.py
```
