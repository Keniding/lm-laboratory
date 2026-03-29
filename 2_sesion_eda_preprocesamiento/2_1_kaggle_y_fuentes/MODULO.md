# 2.1 Kaggle y otras fuentes

## Objetivo

Aprender a localizar datasets de calidad del aire y descargarlos de forma
reproducible cuando se trabaja fuera de Colab.

## Pasos tipicos (API oficial de Kaggle)

1. Crear cuenta en Kaggle y aceptar las reglas del dataset.
2. En el perfil, crear un token de API: se descarga `kaggle.json`.
3. En Windows, colocar el archivo en `C:\Users\<usuario>\.kaggle\kaggle.json`.
4. Instalar el cliente: `pip install kaggle`
5. Descargar un dataset:

```text
kaggle datasets download -d <usuario>/<nombre-dataset>
```

## Limitaciones en el aula

- No compartir `kaggle.json` en el repositorio.
- Verificar licencias de cada dataset antes de redistribuir datos.

## Archivo de apoyo

| Archivo | Proposito |
| --- | --- |
| `2_1_01_instrucciones_descarga_kaggle.py` | Imprime checklist; no requiere credenciales |

## Datos locales del curso

Mientras obtienen datos de Kaggle, pueden usar `0_datos_compartidos/air_quality_sample.csv`.
