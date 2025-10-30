
import streamlit as st

def display_quick_kpis(show_title=True, context_message=True, show_separator=True):
    """
    Affiche les KPIs rapides de l'analyse en cours avec options de personnalisation
    
    Args:
        show_title (bool): Afficher le titre "Analyse Active"
        context_message (bool): Afficher un message contextuel si pas de données
        show_separator (bool): Afficher une séparation après les KPIs
    """
    if "estimate" in st.session_state and "indicators" in st.session_state:
        est = st.session_state["estimate"]
        inds = st.session_state["indicators"]
        
        if show_title:
            st.markdown("### 📊 Analyse Active - Vue d'Ensemble")
        
        kpi_col1, kpi_col2, kpi_col3, kpi_col4, kpi_col5 = st.columns(5)
        
        with kpi_col1:
            st.metric(
                label="Méthode d'Estimation", 
                value=est.get("method", "N/A"),
                delta="Optimisée" if est.get("converged", False) else "En cours"
            )
        
        with kpi_col2:
            st.metric(
                label="Probabilité Défaut", 
                value=f"{inds.get('PD', 0):.2%}",
                delta="Risque" if inds.get('PD', 0) > 0.05 else "Stable"
            )
        
        with kpi_col3:
            st.metric(
                label="Distance to Default", 
                value=f"{inds.get('DD', 0):.2f}",
                delta="Sécurité" if inds.get('DD', 0) > 3 else "Attention"
            )
        
        with kpi_col4:
            st.metric(
                label="Convergence", 
                value="✅ Réussie" if est.get("converged", False) else "🔄 En cours",
                delta=f"{est.get('n_iter', 0)} itérations"
            )
        
        with kpi_col5:
            st.metric(
                label="Spread Crédit", 
                value=f"{inds.get('spread', 0):.2%}",
                delta="Élevé" if inds.get('spread', 0) > 0.03 else "Modéré"
            )
        
        if show_separator:
            st.markdown("---")
        return True
    
    elif context_message:
        st.info("📈 Aucune analyse active. Les KPIs s'afficheront automatiquement après modélisation.")
        if show_separator:
            st.markdown("---")
    
    return False