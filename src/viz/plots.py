"""
Funciones reutilizables de visualización.
DataJam 2026 — Reto 1: Seguridad Empresarial

Convenciones:
- Cada función recibe un DataFrame y devuelve una figura matplotlib
- Usa estilo seaborn-v0_8-whitegrid
- Guarda PNG + CSV de datos subyacentes en el directorio indicado
- Etiquetas y títulos en español
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

try:
    plt.style.use("seaborn-v0_8-whitegrid")
except OSError:
    plt.style.use("seaborn-whitegrid")

COLORES = {
    "primario":   "#C8102E",
    "secundario": "#1A1A2E",
    "femenino":   "#9B59B6",
    "masculino":  "#3498DB",
    "positivo":   "#16A085",
    "negativo":   "#E74C3C",
    "neutro":     "#95A5A6",
    "cat": ["#C8102E", "#2980B9", "#27AE60", "#F39C12", "#8E44AD",
            "#E67E22", "#1ABC9C", "#34495E"],
}

DPI = 150


def _guardar(fig: plt.Figure, ruta: Path, datos: pd.DataFrame | None = None) -> None:
    """Guarda figura PNG y datos CSV opcionales."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(ruta, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    if datos is not None:
        csv_path = ruta.with_suffix(".csv")
        datos.to_csv(csv_path, index=False)
    print(f"  ✓ {ruta.name}")


def barras_ciudades(
    df: pd.DataFrame,
    col_ciudad: str,
    col_valor: str,
    titulo: str,
    etiqueta_y: str,
    destino: Path,
    color: str = "#C8102E",
    resaltar: str | None = "Bogotá D.C.",
) -> None:
    """Gráfico de barras horizontales por ciudad, resaltando una ciudad."""
    df = df.sort_values(col_valor, ascending=True).reset_index(drop=True)
    colores = [COLORES["primario"] if resaltar and resaltar in c else color
               for c in df[col_ciudad]]
    fig, ax = plt.subplots(figsize=(9, 6))
    bars = ax.barh(df[col_ciudad], df[col_valor], color=colores)
    for bar, val in zip(bars, df[col_valor]):
        if not np.isnan(val):
            ax.text(val + 0.3, bar.get_y() + bar.get_height() / 2,
                    f"{val:.1f}%", va="center", fontsize=9)
    ax.set_xlabel(etiqueta_y)
    ax.set_title(titulo, fontweight="bold", pad=10)
    ax.tick_params(axis="y", labelsize=9)
    plt.tight_layout()
    _guardar(fig, destino, df[[col_ciudad, col_valor]])


def barras_comparacion(
    categorias: list,
    valores_a: list,
    valores_b: list,
    etiqueta_a: str,
    etiqueta_b: str,
    titulo: str,
    etiqueta_y: str,
    destino: Path,
    color_a: str = COLORES["femenino"],
    color_b: str = COLORES["masculino"],
) -> None:
    """Gráfico de barras dobles para comparar dos grupos."""
    x = np.arange(len(categorias))
    w = 0.35
    fig, ax = plt.subplots(figsize=(10, 6))
    b1 = ax.bar(x - w / 2, valores_a, w, label=etiqueta_a, color=color_a)
    b2 = ax.bar(x + w / 2, valores_b, w, label=etiqueta_b, color=color_b)
    for bar in list(b1) + list(b2):
        h = bar.get_height()
        if not np.isnan(h):
            ax.text(bar.get_x() + bar.get_width() / 2, h + 0.5,
                    f"{h:.1f}%", ha="center", va="bottom", fontsize=9)
    ax.set_xticks(x)
    ax.set_xticklabels(categorias, rotation=15, ha="right", fontsize=9)
    ax.set_ylabel(etiqueta_y)
    ax.set_title(titulo, fontweight="bold", pad=10)
    ax.legend()
    plt.tight_layout()
    datos = pd.DataFrame({
        "categoria": categorias, etiqueta_a: valores_a, etiqueta_b: valores_b,
    })
    _guardar(fig, destino, datos)


def dispersion_correlacion(
    x: pd.Series,
    y: pd.Series,
    etiquetas: list | None = None,
    titulo: str = "",
    etiqueta_x: str = "",
    etiqueta_y: str = "",
    destino: Path | None = None,
    r: float | None = None,
    p: float | None = None,
) -> plt.Figure:
    """Diagrama de dispersión con línea de regresión y anotación r/p."""
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(x, y, color=COLORES["primario"], s=60, alpha=0.8, zorder=3)
    if etiquetas:
        for xi, yi, lbl in zip(x, y, etiquetas):
            ax.annotate(lbl, (xi, yi), textcoords="offset points",
                        xytext=(5, 3), fontsize=8, alpha=0.9)
    # Línea de regresión
    mask = ~(pd.isna(x) | pd.isna(y))
    if mask.sum() > 2:
        from scipy.stats import linregress
        slope, intercept, *_ = linregress(x[mask], y[mask])
        xline = np.linspace(x[mask].min(), x[mask].max(), 100)
        ax.plot(xline, slope * xline + intercept,
                color=COLORES["secundario"], linewidth=1.5, linestyle="--")
    if r is not None and p is not None:
        sig = "***" if p < 0.001 else ("**" if p < 0.01 else ("*" if p < 0.05 else "n.s."))
        ax.text(0.05, 0.92, f"r = {r:.3f} {sig}\np = {p:.3f}",
                transform=ax.transAxes, fontsize=10,
                bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    ax.set_xlabel(etiqueta_x)
    ax.set_ylabel(etiqueta_y)
    ax.set_title(titulo, fontweight="bold")
    plt.tight_layout()
    if destino:
        datos = pd.DataFrame({"x": x.values, "y": y.values})
        if etiquetas:
            datos["etiqueta"] = etiquetas
        _guardar(fig, destino, datos)
    return fig
