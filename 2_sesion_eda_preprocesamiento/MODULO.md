# Sesion 2: Limpieza, EDA y preprocesamiento

## Duracion orientativa

3.5 a 4 horas.

## Resultado esperado

Dataset limpio, visualizaciones de exploracion, matrices `X_train`, `X_test`,
`y_train`, `y_test` listas para modelar (y escalado numerico coherente).

## Orden de carpetas

1. `2_1_kaggle_y_fuentes` — como obtener datos reales (documentacion)
2. `2_2_limpieza_datos` — NaN, duplicados, tipos
3. `2_3_feature_engineering` — tiempo, categorias, preparacion
4. `2_4_visualizacion_eda` — correlaciones, cajas, histogramas
5. `2_5_split_y_escalado` — particion y `StandardScaler`
6. `2_6_ejercicio_cierre_sesion2` — pipeline integrado y guardado en `artifacts/`

## Tarea entre sesiones (aprox. 1.5 h)

Completar el preprocesamiento del dataset elegido por el equipo y documentar
hallazgos del EDA en celdas Markdown (si usan notebook) o en un informe breve.

## Artefactos generados

El pipeline completo escribe arrays `.npy` en `artifacts/preprocesamiento/` para
reutilizarlos en la sesion 3 sin repetir pasos.
