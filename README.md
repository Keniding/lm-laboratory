# Laboratorio: de Python a un modelo de calidad del aire

Repositorio educativo modular para un intensivo de tres sesiones: fundamentos de
Python, analisis exploratorio con limpieza y preprocesamiento, y regresion con
TensorFlow/Keras sobre datos de calidad del aire.

El diseno pretende replicar la experiencia de un entorno tipo Colab pero **en
local**: mismos comandos Python, control total de archivos y versionado con git.

## Requisitos

- Python 3.10 u superior (3.12 es compatible).
- Aproximadamente 2 GB de espacio libre para dependencias (TensorFlow incluido).

## Instalacion rapida

```text
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -r requirements.txt
```

Si `pip install` falla por permisos en el Python del sistema, use entorno virtual
como arriba o `pip install --user -r requirements.txt`.

Detalles adicionales en `0_entorno_setup/MODULO.md`.

## Estructura numerada

| Carpeta | Contenido |
| --- | --- |
| `0_entorno_setup/` | Guia de entorno local y verificacion de dependencias |
| `0_datos_compartidos/` | CSV de ejemplo y script generador |
| `1_sesion_python_datos/` | Python, NumPy, Pandas, Matplotlib, ejercicio de cierre |
| `2_sesion_eda_preprocesamiento/` | Limpieza, caracteristicas, EDA, split, escalado |
| `3_sesion_tensorflow_keras/` | Conceptos ML, Keras, entrenamiento y metricas |
| `4_proyecto_integracion/` | Flujo end-to-end automatizado |
| `5_notebooks_complementarios/` | Notas para quien use Jupyter |
| `6_temas_transversales/` | Etica y limitaciones |
| `air_quality_lab/` | Codigo Python reutilizable (rutas, limpieza, modelo) |

Cada subcarpeta incluye un archivo `MODULO.md` con objetivos, ejemplos y orden
de lectura. Los archivos de codigo siguen el patron `N_M_descripcion.py`.

## Datos de ejemplo

El archivo `0_datos_compartidos/air_quality_sample.csv` se genera con:

```text
python 0_datos_compartidos/1_1_generar_muestra_calidad_aire.py
```

Incluye valores faltantes y duplicados a proposito para practicar la sesion 2.

## Verificacion automatica

Tras instalar dependencias:

```text
set AIR_LAB_QUICK=1
python scripts/ejecutar_pruebas_repo.py
```

La variable `AIR_LAB_QUICK` reduce epocas de entrenamiento para pruebas rapidas.

Flujo completo corto (regenera CSV y artefactos):

```text
set AIR_LAB_QUICK=1
python 4_proyecto_integracion/4_1_flujo_end_to_end.py
```

## Salidas generadas

Los scripts escriben figuras y modelos bajo `artifacts/` (ignorado por git por
defecto). Incluye `preprocesamiento/*.npy`, `modelos/*.h5` o `*.keras`, y PNG de
graficos.

## Roadmap de sesiones (resumen)

1. **Sesion 1**: tipos de datos, NumPy/Pandas/Matplotlib, exploracion basica de PM2.5.
2. **Sesion 2**: limpieza, ingenieria de caracteristicas, EDA visual, particion y `StandardScaler`.
3. **Sesion 3**: red neuronal densa, entrenamiento con EarlyStopping, MAE/RMSE/R2, guardado del modelo.

## Rol docente sugerido

- Persona A: limpieza y preprocesamiento.
- Persona B: visualizacion y EDA.
- Persona C: modelo Keras y metricas.

Integran en un unico informe o notebook final manteniendo los modulos `.py` como
fuente de verdad.
