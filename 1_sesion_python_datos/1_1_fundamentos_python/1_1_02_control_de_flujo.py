"""
1_1_02_control_de_flujo.py
========================

Condicionales y bucles aplicados a un mini conjunto de mediciones.
"""

from __future__ import annotations


def clasificar_pm25(valor: float) -> str:
    """
    Devuelve una etiqueta textual segun un valor de PM2.5.

    Los umbrales son solo didacticos; las normas oficiales varian por region.
    """
    if valor < 0:
        return "valor_invalido"
    if valor <= 12.0:
        return "bajo"
    if valor <= 35.4:
        return "moderado"
    return "alto"


def main() -> None:
    mediciones: list[float] = [8.0, 22.5, 40.0, -1.0]

    print("Clasificacion con for:")
    for m in mediciones:
        print(m, "->", clasificar_pm25(m))

    print("Iteracion con indice (enumerate):")
    for i, m in enumerate(mediciones):
        print(f"  indice {i}: {m}")

    # while: repetir hasta cumplir condicion
    objetivo: float = 100.0
    acumulado: float = 0.0
    paso: int = 0
    while acumulado < objetivo and paso < 10:
        acumulado += 15.0
        paso += 1
    print("Pasos simulados:", paso, "acumulado:", acumulado)


if __name__ == "__main__":
    main()
