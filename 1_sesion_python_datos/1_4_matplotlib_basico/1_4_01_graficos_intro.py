"""
1_4_01_graficos_intro.py
========================

Graficos basicos con Matplotlib. Si no hay ventana grafica, guarda archivos PNG.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import matplotlib

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from air_quality_lab import rutas

# Backend no interactivo por defecto en servidores/CI
if os.environ.get("MPLBACKEND") is None and os.environ.get("DISPLAY", "") == "":
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    fig_dir = rutas.carpeta_artifacts() / "figuras"
    fig_dir.mkdir(parents=True, exist_ok=True)

    x = np.linspace(0, 10, 50)
    y = np.sin(x) + 0.1 * np.random.default_rng(0).normal(size=x.shape)

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(x, y, color="steelblue", label="serie simulada")
    ax.set_title("Grafico de lineas")
    ax.set_xlabel("Tiempo (unidades arbitrarias)")
    ax.set_ylabel("Valor")
    ax.legend()
    fig.savefig(fig_dir / "1_4_lineas.png", dpi=120, bbox_inches="tight")
    plt.close(fig)

    categorias = ["PM2.5", "PM10", "NO2"]
    valores = [22.0, 35.0, 18.0]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(categorias, valores, color=["#c0392b", "#2980b9", "#27ae60"])
    ax.set_title("Grafico de barras (ejemplo)")
    fig.savefig(fig_dir / "1_4_barras.png", dpi=120, bbox_inches="tight")
    plt.close(fig)

    rng = np.random.default_rng(1)
    a = rng.normal(20, 5, 80)
    b = 0.5 * a + rng.normal(0, 3, 80)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(a, b, alpha=0.5, color="purple")
    ax.set_title("Dispersion: relacion aproximadamente lineal")
    ax.set_xlabel("Variable A")
    ax.set_ylabel("Variable B")
    fig.savefig(fig_dir / "1_4_dispersion.png", dpi=120, bbox_inches="tight")
    plt.close(fig)

    print(f"Figuras guardadas en: {fig_dir}")


if __name__ == "__main__":
    main()
