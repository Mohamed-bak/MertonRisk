
from .merton_model import indicators as _indicators

# Fonction sécurisée pour récupérer les valeurs
def safe_get(indicators, key, default="N/A", format_str="{}"):
    """
    Récupère de manière sécurisée une valeur du dictionnaire d'indicateurs.
    
    Args:
        indicators (dict): Dictionnaire des indicateurs
        key (str): Clé à récupérer
        default: Valeur par défaut si la clé n'existe pas
        format_str (str): Format de sortie (ex: "{:.4f}", "{:.2%}")
    
    Returns:
        str: Valeur formatée ou "N/A" en cas d'erreur
    """
    try:
        value = indicators.get(key, default)
        if value == "N/A" or value is None:
            return "N/A"
        return format_str.format(value)
    except (KeyError, TypeError, ValueError):
        return "N/A"


def compute_indicators(V, sigma_A, D, r, T, return_labels: bool=False):
    """
    Compute the 5 key indicators for the app.
    Returns a dict with *canonical keys* expected by app.py:
      - 'V', 'sigma_A', 'DD', 'PD', 'spread'
    If return_labels=True, also returns a 'labels' dict mapping canonical keys to pretty names.
    """
    out = _indicators(V, sigma_A, D, r, T)  # returns V, sigma_A, DD, PD_T, spread, ...
    ind = {
        "V": out["V"],
        "sigma_A": out["sigma_A"],
        "DD": out["DD"],
        "PD": out["PD_T"],       # map PD_T -> PD for app
        "spread": out["spread"],
    }
    if return_labels:
        labels = {
            "V": "Valeur des actifs (V)",
            "sigma_A": "Volatilité des actifs (σ_A)",
            "DD": "Distance to Default (DD)",
            "PD": "Probabilité de défaut PD(T)",
            "spread": "Spread de crédit implicite",
        }
        return ind, labels
    return ind
