"""
2_4_01_eda_correlaciones_y_distribuciones.py
===========================================

EDA visual: correlaciones, histograma de PM2.5 y boxplot de una variable.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import matplotlib

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

if os.environ.get("MPLBACKEND") is None and os.environ.get("DISPLAY", "") == "":
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

from air_quality_lab import preprocesamiento, rutas


def main() -> None:
    df = preprocesamiento.construir_dataframe_modelado(rutas.csv_muestra_calidad_aire())
    cols = ["PM2.5", "PM10", "NO2", "CO", "O3", "temp", "humedad"]
    subset = df[cols].dropna()

    fig_dir = rutas.carpeta_artifacts() / "figuras"
    fig_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(subset.corr(), annot=True, cmap="coolwarm", ax=ax)
    ax.set_title("Correlacion entre contaminantes y meteorologia (ejemplo)")
    fig.tight_layout()
    fig.savefig(fig_dir / "2_4_heatmap_corr.png", dpi=120)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    axes[0].hist(subset["PM2.5"], bins=30, color="steelblue", edgecolor="white")
    axes[0].set_title("Histograma PM2.5")
    axes[0].set_xlabel("PM2.5")
    sns.boxplot(data=subset, y="NO2", ax=axes[1], color="coral")
    axes[1].set_title("Boxplot NO2")
    fig.tight_layout()
    fig.savefig(fig_dir / "2_4_hist_box.png", dpi=120)
    plt.close(fig)

    print(f"Figuras guardadas en: {fig_dir}")


if __name__ == "__main__":
    main()
