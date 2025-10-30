
def interpret_indicators(ind):
    """
    Interpretations based on canonical keys: V, sigma_A, DD, PD, spread
    """
    notes = []
    DD = ind.get("DD")
    PD = ind.get("PD")
    spread = ind.get("spread")
    sigmaA = ind.get("sigma_A")

    if DD is not None and isinstance(DD, (int, float)):
        if DD > 3:
            notes.append("DD > 3 : coussin de sécurité élevé ; risque de défaut faible.")
        elif DD > 2:
            notes.append("2 < DD ≤ 3 : profil solide, vigilance standard.")
        elif DD > 1:
            notes.append("1 < DD ≤ 2 : risque modéré ; surveiller.")
        else:
            notes.append("DD ≤ 1 : risque de défaut élevé ; stress de crédit.")

    if PD is not None and isinstance(PD, (int, float)):
        if PD < 0.01:
            notes.append("PD(T) < 1% : probabilité de défaut très faible à l'horizon T.")
        elif PD < 0.05:
            notes.append("1% ≤ PD(T) < 5% : risque présent, non négligeable.")
        else:
            notes.append("PD(T) ≥ 5% : risque significatif ; approfondir.")

    if spread is not None and isinstance(spread, (int, float)):
        if spread < 0.01:
            notes.append("Spread < 1% : dette proche du sans risque.")
        elif spread < 0.03:
            notes.append("1%–3% : prime de risque modérée.")
        else:
            notes.append("≥ 3% : prime de risque élevée, coûts de financement tendus.")

    if sigmaA is not None and isinstance(sigmaA, (int, float)):
        if sigmaA < 0.15:
            notes.append("Volatilité des actifs faible : modèle plus stable.")
        elif sigmaA < 0.3:
            notes.append("Volatilité des actifs moyenne : incertitude non négligeable.")
        else:
            notes.append("Volatilité des actifs élevée : forte incertitude.")

    return notes

def recommendations(ind):
    """
    Recommendations using canonical keys.
    """
    recs = []
    DD = ind.get("DD")
    PD = ind.get("PD")
    spread = ind.get("spread")

    if (isinstance(DD, (int, float)) and DD <= 1) or (isinstance(PD, (int, float)) and PD >= 0.05):
        recs += ["Renforcer la structure financière (désendettement, allongement des maturités).",
                 "Limiter l'exposition ; exiger des covenants renforcés."]
    elif (isinstance(DD, (int, float)) and DD <= 2) or (isinstance(PD, (int, float)) and PD >= 0.02):
        recs += ["Surveillance accrue ; scénarios de stress et suivi trimestriel."]
    else:
        recs += ["Profil sain ; maintenir l'exposition et suivre les fondamentaux."]

    if isinstance(spread, (int, float)) and spread >= 0.03:
        recs += ["Évaluer l'impact du coût de la dette sur la rentabilité et les capex."]
    return recs
