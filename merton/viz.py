# merton/viz.py
import math
from typing import Dict, List, Tuple
import matplotlib.pyplot as plt
import numpy as np

ORDER = ["V", "sigma_A", "DD", "PD", "spread"]

_LABELS = {
    "V": "Valeur des actifs (V)",
    "sigma_A": "Volatilité des actifs (σ_A)",
    "DD": "Distance to Default (DD)",
    "PD": "Probabilité de défaut PD(T)",
    "spread": "Spread de crédit implicite",
}

def _title_for(k: str) -> str:
    return _LABELS.get(k, k)

def _to_number(v, allow_zero=True):
    """Convertit en float ou renvoie None si non convertible / NaN."""
    try:
        f = float(v)
        if math.isnan(f) or math.isinf(f):
            return None
        if not allow_zero and f == 0.0:
            return None
        return f
    except Exception:
        return None

def _fmt_value(key: str, v: float) -> str:
    if v is None:
        return "N/A"
    if key in ("sigma_A", "PD", "spread"):
        return f"{v:.2%}"
    if key == "V":
        if abs(v) >= 1e9:
            return f"${v/1e9:.2f} Md"
        if abs(v) >= 1e6:
            return f"${v/1e6:.2f} M"
        if abs(v) >= 1e3:
            return f"${v/1e3:.0f} k"
        return f"${v:,.0f}".replace(",", " ")
    return f"{v:.4f}"

def _default_axis_limits(key: str) -> Tuple[float, float]:
    """Bornes par défaut si valeur manquante."""
    if key == "DD":
        return 0.0, 3.5
    if key == "PD":
        return 0.0, 0.06
    if key == "spread":
        return 0.0, 0.04
    if key == "sigma_A":
        return 0.0, 0.30
    if key == "V":
        return 0.0, 1.0
    return 0.0, 1.0

def _axis_limits(key: str, v: float) -> Tuple[float, float]:
    """Bornes Y adaptées; tolère v=None et zoome si très petit."""
    if v is None:
        return _default_axis_limits(key)
    try:
        if key == "DD":
            hi = max(3.5, (math.ceil(v) if v > 0 else 3.5))
            return 0.0, hi
        if key == "PD":
            # si très petit, zoome vers 2%
            base = 0.02 if v <= 0.002 else 0.06
            hi = max(base, v * 1.5 if v > 0 else base)
            return 0.0, hi
        if key == "spread":
            # si très petit, zoome vers 1.5%
            base = 0.015 if v <= 0.002 else 0.04
            hi = max(base, v * 1.5 if v > 0 else base)
            return 0.0, hi
        if key == "sigma_A":
            hi = max(0.30, v * 1.5 if v > 0 else 0.30)
            return 0.0, hi
        if key == "V":
            hi = max(v * 1.25, v + 1.0)
            return 0.0, hi
        return 0.0, max(v * 1.25, v + 1.0)
    except Exception:
        return _default_axis_limits(key)

def _draw_thresholds(ax, key: str):
    """Lignes de seuils en fond (pas d’erreur si key inconnue)."""
    if key == "DD":
        for lvl in (1, 2, 3):
            ax.axhline(lvl, color="gray", ls="--", lw=1, alpha=0.5)
    elif key == "PD":
        for lvl in (0.01, 0.05):
            ax.axhline(lvl, color="gray", ls="--", lw=1, alpha=0.5)
    elif key == "spread":
        for lvl in (0.01, 0.03):
            ax.axhline(lvl, color="gray", ls="--", lw=1, alpha=0.5)

def _annotate_bar(ax, rect, text: str, orientation: str = "v"):
    if orientation == "v":
        height = rect.get_height()
        ax.annotate(
            text,
            xy=(rect.get_x() + rect.get_width() / 2, height),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )
    else:
        width = rect.get_width()
        ax.annotate(
            text,
            xy=(width, rect.get_y() + rect.get_height() / 2),
            xytext=(5, 0),
            textcoords="offset points",
            ha="left",
            va="center",
            fontsize=9,
            fontweight="bold",
        )

def plot_indicator(name: str, value):
    """
    Figure par indicateur, robuste aux None/NaN.
    Si valeur <= 0, on affiche une petite barre 'cosmétique' (2% de l'axe) + annotation de la vraie valeur.
    """
    key = name
    val = _to_number(value)
    is_missing = val is None

    fig, ax = plt.subplots(figsize=(5, 3.2))
    lo, hi = _axis_limits(key, val)

    # Hauteur cosmétique si valeur manquante ou <= 0
    cosmetic = (hi - lo) * 0.02
    if is_missing:
        plot_val = 0.0
    else:
        plot_val = cosmetic if val <= 0.0 else float(val)

    rects = ax.bar([_title_for(key)], [plot_val], width=0.55,
                   edgecolor="black", linewidth=0.6)
    # Style grisé si manquante
    if is_missing:
        rects[0].set_alpha(0.4)
    # Hachures si on utilise la hauteur cosmétique (valeur réelle ~0)
    if not is_missing and val <= 0.0:
        rects[0].set_hatch("//")
        rects[0].set_alpha(0.8)

    ax.set_ylim(lo, hi)
    _draw_thresholds(ax, key)
    ax.set_title(_title_for(key), loc="left", fontsize=12, pad=8)
    ax.set_ylabel("Valeur")
    ax.grid(axis="y", alpha=0.2)

    # Annotation avec la vraie valeur formatée (même si barre cosmétique)
    label = _fmt_value(key, val)
    _annotate_bar(ax, rects[0], label, orientation="v")

    # Légende discrète si barre cosmétique
    if not is_missing and val <= 0.0:
        ax.text(0.02, 0.95, "≈0 (barre cosmétique)", transform=ax.transAxes,
                fontsize=8, va="top", ha="left", alpha=0.7)

    fig.tight_layout()
    return fig

def plot_indicators(ind_dict: Dict[str, float]) -> List[plt.Figure]:
    figs = []
    for k in ORDER:
        if k not in ind_dict:
            continue
        try:
            figs.append(plot_indicator(k, ind_dict.get(k)))
        except Exception:
            # on ignore silencieusement un indicateur mal formé
            continue
    return figs

# Optionnel: dashboard compact
def plot_dashboard(ind_dict: Dict[str, float]):
    keys = [k for k in ORDER if k in ind_dict]
    n = len(keys)
    if n == 0:
        fig, ax = plt.subplots()
        ax.text(0.5, 0.5, "Aucun indicateur disponible", ha="center", va="center")
        ax.axis("off")
        return fig

    cols = 3
    rows = int(np.ceil(n / cols))
    fig, axes = plt.subplots(rows, cols, figsize=(5 * cols, 3.2 * rows))
    axes = np.array(axes).reshape(-1)

    for i, k in enumerate(keys):
        ax = axes[i]
        val = _to_number(ind_dict.get(k))
        is_missing = val is None
        lo, hi = _axis_limits(k, val)
        plot_val = 0.0 if is_missing else float(val)
        rects = ax.bar([_title_for(k)], [plot_val], width=0.55,
                       edgecolor="black", linewidth=0.6)
        if is_missing:
            rects[0].set_alpha(0.4)
        ax.set_ylim(lo, hi)
        _draw_thresholds(ax, k)
        ax.set_title(_title_for(k), loc="left", fontsize=11)
        ax.set_ylabel("Valeur")
        ax.grid(axis="y", alpha=0.2)
        _annotate_bar(ax, rects[0], _fmt_value(k, val), orientation="v")

    for j in range(i + 1, rows * cols):
        axes[j].axis("off")

    fig.tight_layout()
    return fig
