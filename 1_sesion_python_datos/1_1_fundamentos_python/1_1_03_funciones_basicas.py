"""
1_1_03_funciones_basicas.py
===========================

Funciones puras, parametros por defecto y documentacion breve en docstrings.
"""

from __future__ import annotations


def media_aritmetica(valores: list[float]) -> float:
    """Promedio clasico; lanza ZeroDivisionError si la lista esta vacia."""
    return sum(valores) / len(valores)


def estandarizar(valor: float, media: float, desv: float) -> float:
    """
    Tipifica un valor: (x - media) / desviacion estandar.

    Si desv es 0, devuelve 0.0 para evitar division por cero en ejemplos simples.
    """
    if desv == 0:
        return 0.0
    return (valor - media) / desv


def main() -> None:
    pm: list[float] = [10.0, 14.0, 18.0, 22.0]
    m = media_aritmetica(pm)
    # Desviacion estandar poblacional simple para el ejemplo
    var = sum((x - m) ** 2 for x in pm) / len(pm)
    desv = var**0.5
    print("Media PM2.5:", round(m, 2), "Desv:", round(desv, 2))
    for v in pm:
        z = estandarizar(v, m, desv)
        print(f"  {v} -> z-score {z:.3f}")


if __name__ == "__main__":
    main()
