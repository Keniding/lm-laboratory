"""
1_1_01_variables_y_tipos.py
===========================

Demuestra variables, tipos basicos y estructuras de datos en Python.
Ejecutar con: python 1_sesion_python_datos/1_1_fundamentos_python/1_1_01_variables_y_tipos.py
"""

from __future__ import annotations


def main() -> None:
    # Enteros y flotantes representan cantidades numericas.
    mediciones_dia: int = 24
    promedio_pm25: float = 18.7

    # Las cadenas almacenan texto; las f-strings insertan valores en tiempo de ejecucion.
    estacion: str = "Norte"
    resumen: str = f"Estacion {estacion}: {mediciones_dia} mediciones, PM2.5 medio {promedio_pm25}"
    print(resumen)

    # Booleanos y operadores logicos sirven para condiciones.
    umbral_superado: bool = promedio_pm25 > 15.0
    print("Supera umbral de ejemplo:", umbral_superado)

    # Las listas mantienen orden y permiten repeticiones.
    horas: list[int] = [0, 6, 12, 18]
    horas.append(23)
    print("Horas muestreadas:", horas)

    # Los diccionarios asocian claves a valores (como una tabla pequena en memoria).
    meta: dict[str, str | float] = {
        "contaminante_objetivo": "PM2.5",
        "unidad": "ug/m3",
        "umbral_ejemplo": 15.0,
    }
    print("Metadatos:", meta)


if __name__ == "__main__":
    main()
