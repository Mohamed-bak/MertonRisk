import streamlit as st
import datetime as dt
import pandas as pd

from merton.display_quick_kpis import display_quick_kpis
from merton.merton_model import newton_raphson
from merton.data import fetch_market_data
from merton.indicators import compute_indicators, safe_get
from merton.viz import plot_indicators, plot_dashboard
from merton.interpret import interpret_indicators, recommendations
from merton.report import build_report_pdf, build_report_md

# Configuration de la page avec variables centralisées
APP_CONFIG = {
    "page_title": "MertonRisk | Modélisation du Risque de Crédit",
    "page_icon": "⚡", 
    "layout": "wide",
    "sidebar_state": "expanded",
    "menu_items": {
        'Get Help': 'https://github.com/Mohamed-bak',
        'Report a bug': "https://github.com/Mohamed-bak",
        'About': """
        # MertonRisk v1.0
        
        Application professionnelle de modélisation du risque de crédit 
        basée sur le modèle de Merton (1974).
        
        Développé par Mohamed BAK - ENSA Agadir
        """
    }
}

# Application de la configuration
st.set_page_config(
    page_title=APP_CONFIG["page_title"],
    page_icon=APP_CONFIG["page_icon"],
    layout=APP_CONFIG["layout"],
    initial_sidebar_state=APP_CONFIG["sidebar_state"],
    menu_items=APP_CONFIG["menu_items"]
)

# Header avec template réutilisable
HEADER_TEMPLATE = """
<div style="background: linear-gradient(135deg, #1a237e, #1f77b4); 
            padding: 3rem 2rem; 
            border-radius: 16px; 
            color: white; 
            text-align: center; 
            margin-bottom: 2rem;">
    <h1 style="margin: 0; font-size: 3rem; font-weight: 800; color: white;">⚡MertonRisk</h1>
    <p style="font-size: 1.4rem; font-weight: 600; margin: 1rem 0; color: #e3f2fd;">
        Plateforme Avancée de Modélisation du Risque de Crédit
    </p>
    <p style="font-size: 1.1rem; color: #bbdefb; max-width: 800px; margin: 0 auto; line-height: 1.5;">
        Implémentation du modèle structurel de Merton (1974) pour l'évaluation quantitative 
        du risque de crédit des entreprises cotées
    </p>
</div>
"""

st.markdown(HEADER_TEMPLATE, unsafe_allow_html=True)

# Définition centralisée des tabs
TABS_CONFIG = [
    "🏠 **Accueil & Présentation**",
    "📥 **Sourcing des Données**", 
    "⚙️ **Modélisation & Calculs**",
    "📊 **Visualisations Avancées**",
    "🔍 **Analyse & Interprétation**",
    "📄 **Rapport & Recommandations**",
    "👨‍💼 **À propos de l'Auteur**"
]

# Création des tabs
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs(TABS_CONFIG)

# Style CSS optimisé
TABS_STYLE = """
<style>
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #f0f2f6;
        border-radius: 8px 8px 0px 0px;
        gap: 8px;
        padding: 10px 16px;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #1f77b4;
        color: white;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #e0e0e0;
    }
    
    .stTabs [aria-selected="true"]:hover {
        background-color: #1668a5;
    }
    
    /* Styles pour les cartes de navigation */
    .nav-card {
        border-radius: 16px;
        padding: 25px;
        height: 230px;
        text-align: center;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: 0 4px 10px rgba(0,0,0,0.05);
        border: 1px solid;
        margin-bottom: 10px;
    }
    .card-title {
        margin-bottom: 15px;
        font-weight: 700;
    }
    .card-desc {
        color: #424242;
        font-size: 0.95em;
        line-height: 1.4;
    }
    .nav-btn {
        text-decoration: none;
        padding: 10px 22px;
        border-radius: 8px;
        font-weight: 600;
        color: white;
        display: inline-block;
        text-align: center;
        transition: all 0.2s ease;
    }
    .nav-btn:hover {
        opacity: 0.9;
        transform: scale(1.02);
        color: white;
        text-decoration: none;
    }
</style>
"""

st.markdown(TABS_STYLE, unsafe_allow_html=True)

# === CONTENU DES ONGLETS AVEC ANCRES ===

with tab1:
    st.markdown('<div id="accueil"></div>', unsafe_allow_html=True)
    
    # === SECTION 1 : HERO HEADER PROFESSIONNEL ===
    st.markdown("""
        <div style="
            background: linear-gradient(135deg, #1a237e 0%, #283593 50%, #1f77b4 100%);
            padding: 60px 40px;
            border-radius: 20px;
            color: white;
            text-align: center;
            box-shadow: 0 8px 32px rgba(0,0,0,0.2);
            margin-bottom: 40px;
            border: 1px solid rgba(255,255,255,0.1);
        ">
            <h1 style="font-size: 3em; margin-bottom: 15px; font-weight: 800;">⚡ MertonRisk</h1>
            <p style="font-size: 1.4em; opacity: 0.95; margin-bottom: 10px; font-weight: 300;">
            Plateforme Avancée de Modélisation Quantitative du Risque de Crédit
            </p>
            <div style="background: rgba(255,255,255,0.1); padding: 12px 30px; border-radius: 25px; display: inline-block;">
                <p style="margin: 0; font-size: 1.1em; font-style: italic;">
                Modèle Structurel de Merton (1974) • Analyse en Temps Réel • Reporting Automatisé
                </p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # === SECTION 2 : KPIs RAPIDES ===
    display_quick_kpis()

    # === SECTION 3 : CARTES DE NAVIGATION AVANCÉES ===
    st.markdown("### 🚀 Accès Direct aux Fonctionnalités")

    nav_col1, nav_col2, nav_col3 = st.columns(3)

    with nav_col1:
        # Carte Data Management avec navigation JS
        st.markdown("""
        <div class="nav-card" style="background: linear-gradient(135deg, #e3f2fd, #bbdefb); border-color: #90caf9; cursor: pointer;" 
             onclick="navigateToTab(1)">
            <div>
                <h3 class="card-title" style="color: #1565c0;">📥 Data Management</h3>
                <p class="card-desc">
                    Importez et validez vos données financières depuis Yahoo Finance ou saisies manuelles.
                </p>
            </div>
            <div class="nav-btn" style="background: linear-gradient(135deg, #1976d2, #1565c0);">
                Accéder au Module
            </div>
        </div>
        """, unsafe_allow_html=True)

    with nav_col2:
        # Carte Model Engine avec navigation JS
        st.markdown("""
        <div class="nav-card" style="background: linear-gradient(135deg, #f3e5f5, #e1bee7); border-color: #ce93d8; cursor: pointer;" 
             onclick="navigateToTab(2)">
            <div>
                <h3 class="card-title" style="color: #7b1fa2;">⚙️ Model Engine</h3>
                <p class="card-desc">
                    Lancez les calculs avancés avec Newton-Raphson et analysez les paramètres clés.
                </p>
            </div>
            <div class="nav-btn" style="background: linear-gradient(135deg, #7b1fa2, #6a1b9a);">
                Démarrer l'Analyse
            </div>
        </div>
        """, unsafe_allow_html=True)

    with nav_col3:
        # Carte Executive Reporting avec navigation JS
        st.markdown("""
        <div class="nav-card" style="background: linear-gradient(135deg, #e8f5e8, #c8e6c9); border-color: #a5d6a7; cursor: pointer;" 
             onclick="navigateToTab(5)">
            <div>
                <h3 class="card-title" style="color: #2e7d32;">📋 Executive Reporting</h3>
                <p class="card-desc">
                    Générez automatiquement des rapports détaillés avec recommandations stratégiques.
                </p>
            </div>
            <div class="nav-btn" style="background: linear-gradient(135deg, #388e3c, #2e7d32);">
                Générer le Rapport
            </div>
        </div>
        """, unsafe_allow_html=True)

    # === SECTION 4 : VALEUR AJOUTÉE ET FONCTIONNALITÉS ===
    st.markdown("### 💡 Pourquoi Choisir MertonRisk ?")
    
    value_col1, value_col2 = st.columns([2, 1])

    with value_col1:
        st.markdown("""
        **MertonRisk** révolutionne l'analyse du risque de crédit grâce à une approche quantitative avancée :
        
        #### 🎯 **Précision Scientifique**
        - Implémentation rigoureuse du **modèle structurel de Merton (1974)**
        - Algorithmes d'optimisation **Newton-Raphson** avec fallback pseudo-inverse
        - Calcul des **5 indicateurs fondamentaux** du risque de crédit
        
        #### ⚡ **Efficacité Opérationnelle** 
        - Workflow entièrement automatisé de la donnée au diagnostic
        - Temps d'analyse réduit de **80%** vs méthodes traditionnelles
        - Interface intuitive pour experts et non-experts
        
        #### 📈 **Décision Éclairée**
        - Visualisations interactives et tableaux de bord temps réel
        - Rapports exécutifs générés automatiquement
        - Recommandations stratégiques basées sur l'analyse quantitative
        """)

    with value_col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #fff3e0, #ffecb3); border: 1px solid #ffb74d; border-radius: 12px; padding: 20px; margin-bottom: 20px;">
            <h4 style="color: #ef6c00; margin-bottom: 15px;">🔬 Stack Technique</h4>
            <ul style="color: #424242; padding-left: 20px;">
                <li><strong>Python 3.9+</strong></li>
                <li><strong>Streamlit</strong> - Interface</li>
                <li><strong>NumPy/SciPy</strong> - Calculs</li>
                <li><strong>yFinance</strong> - Data</li>
                <li><strong>Matplotlib</strong> - Viz</li>
            </ul>
        </div>
        
        <div style="background: linear-gradient(135deg, #e8eaf6, #c5cae9); border: 1px solid #7986cb; border-radius: 12px; padding: 20px;">
            <h4 style="color: #3949ab; margin-bottom: 15px;">📊 Métriques Clés</h4>
            <ul style="color: #424242; padding-left: 20px;">
                <li>Distance to Default</li>
                <li>Probabilité de Défaut</li>
                <li>Spread de Crédit</li>
                <li>Valeur Actifs (V)</li>
                <li>Volatilité Actifs (σ)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # === SECTION 5 : WORKFLOW PROFESSIONNEL ===
    st.markdown("### 🔄 Workflow de Modélisation")
    
    # Déterminer l'étape actuelle
    current_step = 1
    if "inputs" in st.session_state:
        current_step = 2
    if "estimate" in st.session_state:
        current_step = 3
    if "indicators" in st.session_state:
        current_step = 4
    
    workflow_col1, workflow_col2, workflow_col3, workflow_col4 = st.columns(4)
    
    workflow_steps = [
        {"num": 1, "title": "Data Acquisition", "desc": "Import des données", "color": "#2196f3", "tab": 1},
        {"num": 2, "title": "Parameter Estimation", "desc": "Calcul V et σ_A", "color": "#9c27b0", "tab": 2},
        {"num": 3, "title": "Risk Analytics", "desc": "Calcul indicateurs", "color": "#4caf50", "tab": 3},
        {"num": 4, "title": "Reporting", "desc": "Rapport final", "color": "#ff9800", "tab": 5}
    ]
    
    for i, step in enumerate(workflow_steps):
        with [workflow_col1, workflow_col2, workflow_col3, workflow_col4][i]:
            is_active = current_step >= step["num"]
            is_current = current_step == step["num"]
            
            bg_color = step["color"] if is_active else "#e0e0e0"
            text_color = "white" if is_active else "#666666"
            border_color = step["color"] if is_current else bg_color
            border_width = "3px" if is_current else "1px"
            cursor_style = "pointer" if is_active else "default"
            
            st.markdown(f"""
            <div style="text-align: center; padding: 15px; cursor: {cursor_style};" 
                 onclick="{'navigateToTab(' + str(step['tab']) + ')' if is_active else ''}">
                <div style="background: {bg_color}; color: {text_color}; width: 60px; height: 60px; border-radius: 50%; 
                            display: flex; align-items: center; justify-content: center; margin: 0 auto 15px; 
                            font-size: 1.5em; font-weight: bold; border: {border_width} solid {border_color};">
                    {step['num']}
                </div>
                <h4 style="color: {step['color'] if is_active else '#666'}; margin-bottom: 10px; font-size: 1.1em;">
                    {step['title']}
                </h4>
                <p style="font-size: 0.85em; color: #666; margin-bottom: 10px;">
                    {step['desc']}
                </p>
                <div style="font-size: 0.8em; color: {step['color']}; font-weight: 600;">
                    {'✅ Terminé' if is_active and not is_current else '🔄 En cours' if is_current else '⏳ En attente'}
                </div>
            </div>
            """, unsafe_allow_html=True)

    # === SECTION 6 : CALL TO ACTION AVEC NAVIGATION JS ===
    st.markdown("---")
    st.markdown("### 🎯 Actions Rapides")
    
    cta_col1, cta_col2, cta_col3, cta_col4 = st.columns(4)
    
    with cta_col1:
        st.markdown("""
        <div style="text-align: center; padding: 20px; border-radius: 12px; background: #e3f2fd; border: 1px solid #90caf9; cursor: pointer;" 
             onclick="navigateToTab(1)">
            <div style="font-size: 2em; margin-bottom: 10px;">📥</div>
            <h4 style="color: #1565c0;">Importer Données</h4>
            <p style="font-size: 0.8em; color: #666;">
            Commencer l'analyse
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with cta_col2:
        st.markdown("""
        <div style="text-align: center; padding: 20px; border-radius: 12px; background: #f3e5f5; border: 1px solid #ce93d8; cursor: pointer;" 
             onclick="navigateToTab(2)">
            <div style="font-size: 2em; margin-bottom: 10px;">⚙️</div>
            <h4 style="color: #7b1fa2;">Lancer Analyse</h4>
            <p style="font-size: 0.8em; color: #666;">
            Calculs Merton
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with cta_col3:
        st.markdown("""
        <div style="text-align: center; padding: 20px; border-radius: 12px; background: #e8f5e8; border: 1px solid #a5d6a7; cursor: pointer;" 
             onclick="navigateToTab(3)">
            <div style="font-size: 2em; margin-bottom: 10px;">📊</div>
            <h4 style="color: #2e7d32;">Visualisations</h4>
            <p style="font-size: 0.8em; color: #666;">
            Graphiques interactifs
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with cta_col4:
        st.markdown("""
        <div style="text-align: center; padding: 20px; border-radius: 12px; background: #fff3e0; border: 1px solid #ffb74d; cursor: pointer;" 
             onclick="navigateToTab(5)">
            <div style="font-size: 2em; margin-bottom: 10px;">📋</div>
            <h4 style="color: #ef6c00;">Générer Rapport</h4>
            <p style="font-size: 0.8em; color: #666;">
            Rapport final
            </p>
        </div>
        """, unsafe_allow_html=True)

    # === SECTION 7 : SCRIPT JS POUR LA NAVIGATION ===
    st.markdown("""
    <script>
    function navigateToTab(tabIndex) {
        // Sélectionner tous les onglets
        const tabs = parent.document.querySelectorAll('[data-baseweb="tab"]');
        
        // Vérifier si l'onglet existe
        if (tabs && tabs[tabIndex]) {
            // Simuler un clic sur l'onglet
            tabs[tabIndex].click();
            
            // Ajouter un effet visuel de feedback
            const clickedElement = event.currentTarget;
            clickedElement.style.transform = 'scale(0.98)';
            setTimeout(() => {
                clickedElement.style.transform = 'scale(1)';
            }, 150);
            
            // Ajouter une notification visuelle
            showNavigationToast(tabIndex);
        }
    }
    
    function showNavigationToast(tabIndex) {
        // Créer une notification toast personnalisée
        const toast = document.createElement('div');
        toast.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: linear-gradient(135deg, #1f77b4, #64b5f6);
            color: white;
            padding: 12px 20px;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.2);
            z-index: 10000;
            font-weight: 600;
            animation: slideIn 0.3s ease;
        `;
        
        const tabNames = [
            "Accueil & Présentation",
            "Sourcing des Données", 
            "Modélisation & Calculs",
            "Visualisations Avancées",
            "Analyse & Interprétation",
            "Rapport & Recommandations",
            "À propos de l'Auteur"
        ];
        
        toast.innerHTML = `🚀 Navigation vers : <strong>${tabNames[tabIndex]}</strong>`;
        document.body.appendChild(toast);
        
        // Supprimer après 3 secondes
        setTimeout(() => {
            toast.style.animation = 'slideOut 0.3s ease';
            setTimeout(() => {
                if (toast.parentNode) {
                    toast.parentNode.removeChild(toast);
                }
            }, 300);
        }, 3000);
    }
    
    // Ajouter des effets hover aux cartes cliquables
    document.addEventListener('DOMContentLoaded', function() {
        const clickableCards = document.querySelectorAll('[onclick*="navigateToTab"]');
        clickableCards.forEach(card => {
            card.style.transition = 'all 0.2s ease';
            card.addEventListener('mouseenter', function() {
                if (!this.style.transform || !this.style.transform.includes('scale(0.98)')) {
                    this.style.transform = 'translateY(-2px)';
                    this.style.boxShadow = '0 6px 20px rgba(0,0,0,0.1)';
                }
            });
            card.addEventListener('mouseleave', function() {
                if (!this.style.transform || !this.style.transform.includes('scale(0.98)')) {
                    this.style.transform = 'translateY(0)';
                    this.style.boxShadow = '0 4px 12px rgba(0,0,0,0.05)';
                }
            });
        });
        
        // Ajouter des styles d'animation
        const style = document.createElement('style');
        style.textContent = `
            @keyframes slideIn {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
            @keyframes slideOut {
                from { transform: translateX(0); opacity: 1; }
                to { transform: translateX(100%); opacity: 0; }
            }
        `;
        document.head.appendChild(style);
    });
    </script>
    
    <style>
    .nav-card {
        border-radius: 16px;
        padding: 25px;
        height: 230px;
        text-align: center;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: 0 4px 12px rgba(0,0,0,0.05);
        border: 1px solid;
        margin-bottom: 10px;
        transition: all 0.2s ease;
        cursor: pointer;
    }
    .nav-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.1);
    }
    .card-title {
        margin-bottom: 15px;
        font-weight: 700;
    }
    .card-desc {
        color: #424242;
        font-size: 0.95em;
        line-height: 1.4;
    }
    .nav-btn {
        text-decoration: none;
        padding: 10px 22px;
        border-radius: 8px;
        font-weight: 600;
        color: white;
        display: inline-block;
        text-align: center;
        transition: all 0.2s ease;
    }
    
    /* Styles pour les étapes du workflow */
    [onclick*="navigateToTab"] {
        transition: all 0.2s ease !important;
    }
    </style>
    """, unsafe_allow_html=True)

    # === SECTION 8 : MESSAGE CONTEXTUEL ===
    st.markdown("---")
    
    if "estimate" not in st.session_state:
        st.success("""
        ## 🚀 Pour Commencer
        
        **Étape 1 :** Cliquez sur **📥 Data Management** ou rendez-vous dans l'onglet **📥 Sourcing des Données** pour importer vos données financières
        - Données Yahoo Finance ou saisie manuelle
        - Configuration des paramètres de risque
        
        **Étape 2 :** Une fois les données chargées, accédez à l'onglet **⚙️ Modélisation & Calculs** pour lancer l'analyse
        """)
    elif "indicators" in st.session_state:
        st.success("""
        ## ✅ Analyse Terminée avec Succès !
        
        Vos résultats sont maintenant disponibles. Cliquez sur :
        - **📊 Visualisations** : Graphiques et tableaux de bord interactifs
        - **🔍 Analyse & Interprétation** : Analyse détaillée des indicateurs  
        - **📋 Executive Reporting** : Rapport complet avec recommandations stratégiques
        """)
    else:
        st.info("""
        ## ⚠️ Analyse en Cours
        
        Vos données ont été importées avec succès. 
        Cliquez sur **⚙️ Model Engine** ou rendez-vous dans l'onglet **⚙️ Modélisation & Calculs** pour finaliser l'analyse.
        """)


with tab2:
    st.markdown('<div id="donnees"></div>', unsafe_allow_html=True)
    st.header("📥 Importation des données")
    # === HEADER AVEC NAVIGATION ===
    col1, col2 = st.columns([3, 1])

    # === KPIs RAPIDES ===
    has_kpis = display_quick_kpis()
    
    if not has_kpis:
        st.info("📈 **Pour commencer :** Importez vos données financières ci-dessous pour activer l'analyse MertonRisk.")
    


    
    # === SELECTION SOURCE DONNEES ===
    st.markdown("### 🔧 Configuration des Données")
    source = st.radio("**Source de données**", ["Yahoo Finance (yf)", "Saisie manuelle"], horizontal=True, 
                     help="Choisissez la source de vos données financières")
    
    st.markdown("---")
    
    if source == "Yahoo Finance (yf)":
        # === SECTION YAHOO FINANCE ===
        st.markdown("#### 📊 Données Marché Yahoo Finance")
        
        # Configuration du ticker
        ticker_col1, ticker_col2 = st.columns([2, 1])
        with ticker_col1:
            ticker = st.text_input("**Symbole Boursier (Ticker)**", "AAPL", 
                                 placeholder="ex: AAPL, TSLA, MSFT",
                                 help="Symbole boursier de l'entreprise sur Yahoo Finance")
        with ticker_col2:
            st.markdown("""
            <div style="background: #e3f2fd; padding: 15px; border-radius: 8px; border-left: 4px solid #2196f3;">
                <p style="margin: 0; font-size: 0.9em; color: #1565c0;">
                <strong>💡 Exemples :</strong><br>
                AAPL, TSLA, MSFT<br>
                GOOGL, AMZN, NFLX
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        # Période et paramètres temporels
        st.markdown("#### 📅 Période d'Analyse")
        period_col1, period_col2, period_col3 = st.columns(3)
        with period_col1:
            start = st.date_input("**Date de début**", 
                                dt.date.today() - dt.timedelta(days=365),
                                help="Date de début pour le calcul de la volatilité historique")
        with period_col2:
            end = st.date_input("**Date de fin**", 
                              dt.date.today(),
                              help="Date de fin pour le calcul de la volatilité historique")
        with period_col3:
            T = st.number_input("**Horizon T (années)**", 
                              value=1.0, 
                              min_value=0.1, 
                              max_value=10.0,
                              step=0.25, 
                              format="%.2f", 
                              help="Horizon temporel pour le calcul du risque de crédit")
        
        # Paramètres financiers
        st.markdown("#### 💰 Paramètres Financiers")
        finance_col1, finance_col2 = st.columns(2)
        with finance_col1:
            r = st.number_input("**Taux sans risque r (annuel)**", 
                              value=0.02, 
                              min_value=0.0,
                              max_value=0.2,
                              step=0.005, 
                              format="%.4f", 
                              help="Taux sans risque annuel en décimal (ex: 0.02 pour 2%)")
        with finance_col2:
            D = st.number_input("**Dette D (à l'horizon T)**", 
                              value=120.0, 
                              min_value=0.0,
                              step=10.0, 
                              format="%.2f", 
                              help="Montant total de la dette à échéance T en millions")
        
        # Bouton d'action principal
        st.markdown("---")
        action_col1, action_col2, action_col3 = st.columns([2, 1, 2])
        with action_col2:
            if st.button("🚀 **Télécharger & Estimer**", 
                        type="primary", 
                        use_container_width=True,
                        key="yf_estimate"):
                with st.spinner("📡 Téléchargement des données marché..."):
                    try:
                        data = fetch_market_data(ticker, start.isoformat(), end.isoformat())
                        E_obs = data["last_price"]
                        sigma_E = data["equity_vol_annual"]
                        
                        # Affichage des données récupérées
                        st.success("✅ **Données marché récupérées avec succès**")
                        
                        # Métriques des données
                        data_col1, data_col2 = st.columns(2)
                        with data_col1:
                            st.metric(
                                label="**Dernier prix equity**", 
                                value=f"{E_obs:.2f} $",
                                delta="Prix actuel"
                            )
                        with data_col2:
                            st.metric(
                                label="**Volatilité annualisée**", 
                                value=f"{sigma_E:.2%}",
                                delta="Risque historique"
                            )
                        
                        # Estimation Merton
                        with st.spinner("🔬 Estimation des paramètres Merton en cours..."):
                            est = newton_raphson(E_obs=E_obs, sigma_E=sigma_E, D=D, r=r, T=T)
                        
                        # Sauvegarde des données
                        st.session_state["inputs"] = {
                            "source": "yf", "ticker": ticker, "r": r, "D": D, "T": T,
                            "E_obs": E_obs, "sigma_E": sigma_E
                        }
                        st.session_state["estimate"] = est
                        
                        # Résultats de l'estimation
                        st.success(f"""
                        ✅ **Estimation réussie !** 
                        
                        **Méthode :** {est['method']}  
                        **Itérations :** {est['n_iter']}  
                        **Convergence :** {'✅ Oui' if est['converged'] else '❌ Non'}
                        """)
                        
                        # Bouton de navigation vers la modélisation
                        st.markdown("---")
                        nav_col1, nav_col2, nav_col3 = st.columns([1, 2, 1])
                        with nav_col2:
                            if st.button("📊 **Voir les Résultats d'Analyse →**", 
                                       type="secondary", 
                                       use_container_width=True):
                                st.markdown("""
                                <script>
                                    navigateToTab(2);
                                </script>
                                """, unsafe_allow_html=True)
                        
                    except Exception as e:
                        st.error(f"""
                        ❌ **Erreur lors du téléchargement**
                        
                        **Détails :** {e}
                        
                        💡 **Vérifiez :**
                        - La connexion internet
                        - La validité du symbole boursier
                        - La période sélectionnée
                        """)
    
    else:  # Saisie manuelle
        # === SECTION SAISIE MANUELLE ===
        st.markdown("#### ✍️ Saisie Manuelle des Paramètres")
        
        st.markdown("#### 📊 Paramètres d'Entrée")
        input_col1, input_col2 = st.columns(2)
        
        with input_col1:
            E_obs = st.number_input("**Valeur de l'equity E_obs**", 
                                  value=100.0, 
                                  min_value=0.0,
                                  step=1.0, 
                                  help="Valeur marchande des capitaux propres en millions")
            sigma_E = st.number_input("**Volatilité annualisée equity σ_E**", 
                                    value=0.30, 
                                    min_value=0.01,
                                    max_value=2.0,
                                    step=0.01, 
                                    format="%.4f", 
                                    help="Volatilité historique annualisée des capitaux propres")
        
        with input_col2:
            D = st.number_input("**Dette D (à horizon T)**", 
                              value=120.0, 
                              min_value=0.0,
                              step=10.0, 
                              format="%.2f",
                              help="Montant total de la dette à échéance T en millions")
            T = st.number_input("**Horizon T (années)**", 
                              value=1.0, 
                              min_value=0.1,
                              max_value=10.0,
                              step=0.25, 
                              format="%.2f",
                              help="Horizon temporel pour le calcul du risque")
        
        r = st.number_input("**Taux sans risque r**", 
                          value=0.02, 
                          min_value=0.0,
                          max_value=0.2,
                          step=0.005, 
                          format="%.4f",
                          help="Taux sans risque annuel en décimal")
        
        # Bouton d'action pour saisie manuelle
        st.markdown("---")
        action_col1, action_col2, action_col3 = st.columns([2, 1, 2])
        with action_col2:
            if st.button("🚀 **Estimer (Newton-Raphson)**", 
                        type="primary", 
                        use_container_width=True,
                        key="manual_estimate"):
                with st.spinner("🔬 Calcul des paramètres Merton en cours..."):
                    try:
                        est = newton_raphson(E_obs=E_obs, sigma_E=sigma_E, D=D, r=r, T=T)
                        st.session_state["inputs"] = {
                            "source": "manual", "r": r, "D": D, "T": T, 
                            "E_obs": E_obs, "sigma_E": sigma_E
                        }
                        st.session_state["estimate"] = est
                        
                        st.success(f"""
                        ✅ **Estimation réussie !** 
                        
                        **Méthode :** {est['method']}  
                        **Itérations :** {est['n_iter']}  
                        **Convergence :** {'✅ Oui' if est['converged'] else '❌ Non'}
                        """)
                        
                        # Bouton de navigation
                        st.markdown("---")
                        nav_col1, nav_col2, nav_col3 = st.columns([1, 2, 1])
                        with nav_col2:
                            if st.button("📊 **Analyser les Résultats →**", 
                                       type="secondary", 
                                       use_container_width=True):
                                st.markdown("""
                                <script>
                                    navigateToTab(2);
                                </script>
                                """, unsafe_allow_html=True)
                        
                    except Exception as e:
                        st.error(f"""
                        ❌ **Erreur lors de l'estimation**
                        
                        **Détails :** {e}
                        
                        💡 **Vérifiez :**
                        - La cohérence des paramètres saisis
                        - Les valeurs numériques valides
                        """)

with tab3:
    st.markdown('<div id="modelisation"></div>', unsafe_allow_html=True)
    
    # === HEADER AVEC NAVIGATION ===
 

    st.header("⚙️ Modélisation & Calculs")

    
    if "estimate" not in st.session_state:
        st.info("""
        ℹ️ **Données manquantes** 
        
        Veuillez d'abord importer et estimer vos données dans l'onglet **📥 Sourcing des Données**.
        
        👉 [Accéder aux données](#donnees)
        """)
    else:
        est = st.session_state["estimate"]
        params = st.session_state.get("inputs", {})
        V = est["V"]
        sigma_A = est["sigma_A"]
        D = params["D"]
        r = params["r"]
        T = params["T"]
        
        # === KPIs RAPIDES ===
        has_kpis = display_quick_kpis()
        
        # Calcul des indicateurs
        try:
            inds = compute_indicators(V, sigma_A, D, r, T)
            st.session_state["indicators"] = inds
        except Exception as e:
            st.error(f"❌ Erreur lors du calcul des indicateurs: {e}")
            inds = {}
            st.session_state["indicators"] = {}
        
        # === SECTION PARAMÈTRES ESTIMÉS ===
        st.markdown("### 📐 Paramètres Estimés du Modèle")
        
        param_col1, param_col2 = st.columns(2)
        
        with param_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #e3f2fd, #bbdefb); 
                        padding: 20px; 
                        border-radius: 12px; 
                        border: 1px solid #90caf9;
                        text-align: center;">
                <h3 style="color: #1565c0; margin-bottom: 15px;">💰 Valeur des Actifs</h3>
                <div style="font-size: 2em; font-weight: 800; color: #1976d2;">
                    {:.2f} $
                </div>
                <p style="color: #424242; margin-top: 10px;">
                Valeur totale estimée des actifs de l'entreprise
                </p>
            </div>
            """.format(V), unsafe_allow_html=True)
        
        with param_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #f3e5f5, #e1bee7); 
                        padding: 20px; 
                        border-radius: 12px; 
                        border: 1px solid #ce93d8;
                        text-align: center;">
                <h3 style="color: #7b1fa2; margin-bottom: 15px;">📈 Volatilité des Actifs</h3>
                <div style="font-size: 2em; font-weight: 800; color: #9c27b0;">
                    {:.2%}
                </div>
                <p style="color: #424242; margin-top: 10px;">
                Volatilité implicite estimée des actifs
                </p>
            </div>
            """.format(sigma_A), unsafe_allow_html=True)
        
        # === SECTION DIAGNOSTICS ===
        st.markdown("### 🔍 Diagnostics de Convergence")
        
        diag_col1, diag_col2, diag_col3, diag_col4 = st.columns(4)
        
        with diag_col1:
            status_color = "#4caf50" if est.get("converged", False) else "#f44336"
            status_icon = "✅" if est.get("converged", False) else "❌"
            st.markdown("""
            <div style="text-align: center; padding: 15px; background: #f8f9fa; border-radius: 10px;">
                <div style="font-size: 1.5em; margin-bottom: 10px;">{}</div>
                <h4 style="color: {};">Convergence</h4>
                <p style="color: #666; font-size: 0.9em;">{}</p>
            </div>
            """.format(status_icon, status_color, "Réussie" if est.get("converged", False) else "Échouée"), 
            unsafe_allow_html=True)
        
        with diag_col2:
            st.markdown("""
            <div style="text-align: center; padding: 15px; background: #f8f9fa; border-radius: 10px;">
                <div style="font-size: 1.5em; margin-bottom: 10px;">⚙️</div>
                <h4 style="color: #2196f3;">Méthode</h4>
                <p style="color: #666; font-size: 0.9em;">{}</p>
            </div>
            """.format(est.get("method", "N/A")), unsafe_allow_html=True)
        
        with diag_col3:
            st.markdown("""
            <div style="text-align: center; padding: 15px; background: #f8f9fa; border-radius: 10px;">
                <div style="font-size: 1.5em; margin-bottom: 10px;">🔄</div>
                <h4 style="color: #ff9800;">Itérations</h4>
                <p style="color: #666; font-size: 0.9em;">{}</p>
            </div>
            """.format(est.get("n_iter", "N/A")), unsafe_allow_html=True)
        
        with diag_col4:
            residual = est.get('residual_f1', 0)
            residual_color = "#4caf50" if residual < 1e-6 else "#ff9800" if residual < 1e-4 else "#f44336"
            st.markdown("""
            <div style="text-align: center; padding: 15px; background: #f8f9fa; border-radius: 10px;">
                <div style="font-size: 1.5em; margin-bottom: 10px;">🎯</div>
                <h4 style="color: {};">Précision</h4>
                <p style="color: #666; font-size: 0.9em;">{:.2e}</p>
            </div>
            """.format(residual_color, residual), unsafe_allow_html=True)
        
        # === SECTION INDICATEURS DE RISQUE ===
        st.markdown("### 📊 Indicateurs de Risque Calculés")
        
        # Cartes des indicateurs principaux
        risk_col1, risk_col2, risk_col3 = st.columns(3)
        
        with risk_col1:
            dd_value = safe_get(inds, 'DD', format_str="{:.4f}")
            dd_color = "#4caf50" if inds.get('DD', 0) > 3 else "#ff9800" if inds.get('DD', 0) > 2 else "#f44336"
            st.markdown("""
            <div style="background: linear-gradient(135deg, #e8f5e8, #c8e6c9); 
                        padding: 20px; 
                        border-radius: 12px; 
                        border: 1px solid #a5d6a7;
                        text-align: center;">
                <h4 style="color: #2e7d32; margin-bottom: 15px;">🛡️ Distance to Default</h4>
                <div style="font-size: 1.8em; font-weight: 800; color: {};">
                    {}
                </div>
                <p style="color: #424242; margin-top: 10px; font-size: 0.9em;">
                Distance avant le défaut (écarts-types)
                </p>
            </div>
            """.format(dd_color, dd_value), unsafe_allow_html=True)
        
        with risk_col2:
            pd_value = safe_get(inds, 'PD', format_str="{:.4%}")
            pd_color = "#f44336" if inds.get('PD', 0) > 0.05 else "#ff9800" if inds.get('PD', 0) > 0.01 else "#4caf50"
            st.markdown("""
            <div style="background: linear-gradient(135deg, #ffebee, #ffcdd2); 
                        padding: 20px; 
                        border-radius: 12px; 
                        border: 1px solid #ef9a9a;
                        text-align: center;">
                <h4 style="color: #c62828; margin-bottom: 15px;">📉 Probabilité Défaut</h4>
                <div style="font-size: 1.8em; font-weight: 800; color: {};">
                    {}
                </div>
                <p style="color: #424242; margin-top: 10px; font-size: 0.9em;">
                Probabilité de défaut à l'horizon T
                </p>
            </div>
            """.format(pd_color, pd_value), unsafe_allow_html=True)
        
        with risk_col3:
            spread_value = safe_get(inds, 'spread', format_str="{:.4%}")
            spread_color = "#f44336" if inds.get('spread', 0) > 0.05 else "#ff9800" if inds.get('spread', 0) > 0.02 else "#4caf50"
            st.markdown("""
            <div style="background: linear-gradient(135deg, #fff3e0, #ffecb3); 
                        padding: 20px; 
                        border-radius: 12px; 
                        border: 1px solid #ffb74d;
                        text-align: center;">
                <h4 style="color: #ef6c00; margin-bottom: 15px;">💸 Spread Crédit</h4>
                <div style="font-size: 1.8em; font-weight: 800; color: {};">
                    {}
                </div>
                <p style="color: #424242; margin-top: 10px; font-size: 0.9em;">
                Spread de crédit implicite
                </p>
            </div>
            """.format(spread_color, spread_value), unsafe_allow_html=True)
        
        # === TABLEAU DÉTAILLÉ ===
        st.markdown("#### 📋 Synthèse des Résultats")
        
        indicators_data = {
            "Indicateur": ["Distance to Default (DD)", "Probabilité de Défaut PD(T)", "Spread de crédit", 
                          "Valeur des actifs (V)", "Volatilité des actifs (σ_A)"],
            "Valeur": [
                safe_get(inds, 'DD', format_str="{:.4f}"),
                safe_get(inds, 'PD', format_str="{:.4%}"),
                safe_get(inds, 'spread', format_str="{:.4%}"),
                safe_get(inds, 'V', format_str="{:.2f} $"),
                safe_get(inds, 'sigma_A', format_str="{:.4f}")
            ],
            "Interprétation": [
                "Distance avant le défaut (écarts-types)",
                "Probabilité de défaut à l'horizon T",
                "Spread de crédit implicite",
                "Valeur totale estimée des actifs",
                "Volatilité estimée des actifs"
            ]
        }
        
        st.dataframe(pd.DataFrame(indicators_data), use_container_width=True, hide_index=True)
        
        # === BOUTONS DE NAVIGATION ===
st.markdown("---")
st.markdown("### 🚀 Prochaines Étapes")

nav_col1, nav_col2, nav_col3 = st.columns(3)

with nav_col1:
    st.markdown("""
    <a href="#visualisations" style="text-decoration: none;">
        <div style="
            background: linear-gradient(135deg, #2196f3, #1976d2);
            color: white;
            padding: 15px;
            border-radius: 10px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s ease;
            border: none;
        " onmouseover="this.style.transform='translateY(-2px)'; this.style.boxShadow='0 4px 12px rgba(33, 150, 243, 0.3)';" 
        onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='none';">
            <div style="font-size: 1.5em; margin-bottom: 8px;">📊</div>
            <strong>Explorer Visualisations</strong>
            <div style="font-size: 0.8em; opacity: 0.9; margin-top: 5px;">Graphiques interactifs</div>
        </div>
    </a>
    """, unsafe_allow_html=True)

with nav_col2:
    st.markdown("""
    <a href="#analyse" style="text-decoration: none;">
        <div style="
            background: linear-gradient(135deg, #9c27b0, #7b1fa2);
            color: white;
            padding: 15px;
            border-radius: 10px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s ease;
            border: none;
        " onmouseover="this.style.transform='translateY(-2px)'; this.style.boxShadow='0 4px 12px rgba(156, 39, 176, 0.3)';" 
        onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='none';">
            <div style="font-size: 1.5em; margin-bottom: 8px;">🔍</div>
            <strong>Analyser les Résultats</strong>
            <div style="font-size: 0.8em; opacity: 0.9; margin-top: 5px;">Interprétation détaillée</div>
        </div>
    </a>
    """, unsafe_allow_html=True)

with nav_col3:
    st.markdown("""
    <a href="#rapport" style="text-decoration: none;">
        <div style="
            background: linear-gradient(135deg, #4caf50, #388e3c);
            color: white;
            padding: 15px;
            border-radius: 10px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s ease;
            border: none;
        " onmouseover="this.style.transform='translateY(-2px)'; this.style.boxShadow='0 4px 12px rgba(76, 175, 80, 0.3)';" 
        onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='none';">
            <div style="font-size: 1.5em; margin-bottom: 8px;">📋</div>
            <strong>Générer Rapport</strong>
            <div style="font-size: 0.8em; opacity: 0.9; margin-top: 5px;">Rapport complet</div>
        </div>
    </a>
    """, unsafe_allow_html=True)

# Instructions pour l'utilisateur
st.info("💡 **Navigation :** Cliquez sur les boutons ci-dessus, puis sélectionnez l'onglet correspondant dans le menu de navigation principal.")

with tab4:
    st.markdown('<div id="visualisations"></div>', unsafe_allow_html=True)
    st.header("📊 Visualisations")
    
    # === KPIs RAPIDES ===
    has_kpis = display_quick_kpis()
    
    if "indicators" not in st.session_state or not st.session_state["indicators"]:
        st.info("""
        📈 **Visualisations en attente** 
        
        Veuillez d'abord effectuer l'estimation dans l'onglet **⚙️ Modélisation & Calculs** pour générer les graphiques.
        
        👉 [Accéder à la modélisation](#modelisation)
        """)
    else:
        try:
            inds = st.session_state["indicators"]

            # Vérification des données
            required_keys = ['V', 'sigma_A', 'DD', 'PD', 'spread']
            missing = [k for k in required_keys if k not in inds]
            if missing:
                st.error(f"""
                ❌ **Données incomplètes**
                
                **Clés manquantes :** {', '.join(missing)}
                
                💡 **Solution :** Relancez l'estimation dans l'onglet Modélisation
                """)
            else:
                # === SELECTION DU MODE D'AFFICHAGE ===
                st.markdown("### 🎛️ Configuration des Visualisations")
                mode = st.radio(
                    "**Mode d'affichage**",
                    ["📊 Vue d'ensemble (Dashboard)", "🎯 Cartes détaillées", "🔄 Les deux vues"],
                    index=0,
                    horizontal=True,
                    help="Choisissez le format d'affichage des visualisations"
                )
                
                st.markdown("---")

                # === VUE D'ENSEMBLE (DASHBOARD) ===
                if mode in ["📊 Vue d'ensemble (Dashboard)", "🔄 Les deux vues"]:
                    st.markdown("### 📈 Tableau de Bord Global")
                    
                    with st.spinner("🖼️ Génération du dashboard en cours..."):
                        fig_dash = plot_dashboard(inds)
                        if fig_dash:
                            # Affichage du dashboard
                            st.pyplot(fig_dash, clear_figure=True, use_container_width=True)
                            
                            # Options d'export
                            export_col1, export_col2, export_col3 = st.columns([2, 1, 1])
                            with export_col1:
                                st.success("✅ **Dashboard généré avec succès**")
                            with export_col2:
                                # Export PNG
                                import io
                                buf_dash = io.BytesIO()
                                fig_dash.savefig(buf_dash, format="png", dpi=300, bbox_inches="tight")
                                st.download_button(
                                    "📥 Télécharger PNG",
                                    buf_dash.getvalue(),
                                    file_name="merton_dashboard.png",
                                    mime="image/png",
                                    use_container_width=True
                                )
                            with export_col3:
                                # Export PDF
                                buf_pdf = io.BytesIO()
                                fig_dash.savefig(buf_pdf, format="pdf", bbox_inches="tight")
                                st.download_button(
                                    "📥 Télécharger PDF",
                                    buf_pdf.getvalue(),
                                    file_name="merton_dashboard.pdf",
                                    mime="application/pdf",
                                    use_container_width=True
                                )
                        else:
                            st.warning("⚠️ Aucun dashboard généré par la fonction plot_dashboard")
                    
                    if mode == "📊 Vue d'ensemble (Dashboard)":
                        st.markdown("---")

                # === CARTES DÉTAILLÉES ===
                if mode in ["🎯 Cartes détaillées", "🔄 Les deux vues"]:
                    if mode == "🔄 Les deux vues":
                        st.markdown("### 🎯 Analyse Détaillée par Indicateur")
                    
                    with st.spinner("📊 Génération des graphiques détaillés..."):
                        figs = plot_indicators(inds)
                        if figs:
                            # Statistiques des visualisations
                            st.info(f"📋 **{len(figs)} graphique(s) généré(s)** - Explorez chaque indicateur en détail")
                            
                            for i, fig in enumerate(figs):
                                # Titre de la figure
                                figure_titles = [
                                    "💰 Structure du Capital & Actifs",
                                    "🛡️ Distance to Default & Risque de Défaut", 
                                    "📈 Volatilités Comparées",
                                    "💸 Spread de Crédit & Prime de Risque"
                                ]
                                title = figure_titles[i] if i < len(figure_titles) else f"Graphique {i+1}"
                                
                                st.markdown(f"#### {title}")
                                
                                # Affichage de la figure
                                st.pyplot(fig, clear_figure=True, use_container_width=True)
                                

                                
                                if i < len(figs) - 1:
                                    st.markdown("---")
                        else:
                            st.warning("⚠️ Aucune visualisation détaillée générée")

                # === RÉSUMÉ VISUEL DES INDICATEURS ===
                st.markdown("---")
                st.markdown("### 📋 Synthèse Visuelle des Résultats")
                
                # Cartes des indicateurs clés
                metric_col1, metric_col2, metric_col3, metric_col4, metric_col5 = st.columns(5)
                
                with metric_col1:
                    st.metric(
                        label="Valeur Actifs", 
                        value=f"{inds.get('V', 0):.0f}M$",
                        delta="Valeur totale"
                    )
                
                with metric_col2:
                    st.metric(
                        label="Volatilité Actifs", 
                        value=f"{inds.get('sigma_A', 0):.1%}",
                        delta="Risque actifs"
                    )
                
                with metric_col3:
                    dd_color = "normal" if inds.get('DD', 0) > 2.5 else "off"
                    st.metric(
                        label="Distance Default", 
                        value=f"{inds.get('DD', 0):.2f}",
                        delta="Sécurité" if inds.get('DD', 0) > 3 else "Risque",
                        delta_color=dd_color
                    )
                
                with metric_col4:
                    pd_color = "inverse" if inds.get('PD', 0) > 0.05 else "normal"
                    st.metric(
                        label="Probabilité Défaut", 
                        value=f"{inds.get('PD', 0):.2%}",
                        delta="Risque" if inds.get('PD', 0) > 0.05 else "Stable",
                        delta_color=pd_color
                    )
                
                with metric_col5:
                    spread_color = "inverse" if inds.get('spread', 0) > 0.03 else "normal"
                    st.metric(
                        label="Spread Crédit", 
                        value=f"{inds.get('spread', 0):.2%}",
                        delta="Coût" if inds.get('spread', 0) > 0.03 else "Faible",
                        delta_color=spread_color
                    )

                # === BOUTONS DE NAVIGATION ===
                st.markdown("---")
                st.markdown("### 🚀 Étapes Suivantes")
                
                nav_col1, nav_col2 = st.columns(2)
                
                with nav_col1:
                    if st.button("🔍 Analyser en Détail →", use_container_width=True, key="nav_viz_to_analysis"):
                        st.info("👆 **Action :** Sélectionnez l'onglet **🔍 Analyse & Interprétation** pour une analyse approfondie")
                
                with nav_col2:
                    if st.button("📋 Générer Rapport →", use_container_width=True, key="nav_viz_to_report"):
                        st.info("👆 **Action :** Sélectionnez l'onglet **📄 Rapport & Recommandations** pour le rapport final")

        except Exception as e:
            st.error(f"""
            ❌ **Erreur lors de la génération des visualisations**
            
            **Détails :** {e}
            
            💡 **Solutions possibles :**
            - Vérifiez l'intégrité des données
            - Relancez l'estimation des paramètres
            - Contactez le support technique
            """)

with tab5:
    st.markdown('<div id="analyse"></div>', unsafe_allow_html=True)
    
    # === HEADER AVEC NAVIGATION ===
    col1, col2 = st.columns([3, 1])
    st.header("🔍 Analyse & Interprétation")
    
    if "indicators" not in st.session_state or not st.session_state["indicators"]:
        st.info("""
        📊 **Analyse en attente** 
        
        Les résultats d'analyse s'afficheront automatiquement après la modélisation et la génération des indicateurs.
        
        👉 [Lancer l'analyse](#modelisation)
        """)
    else:
        try:
            # === KPIs RAPIDES ===
            has_kpis = display_quick_kpis()
            
            notes = interpret_indicators(st.session_state["indicators"])
            st.session_state["interpretations"] = notes
            
            indicators = st.session_state["indicators"]
            
            # === SCORE DE RISQUE GLOBAL ===
            st.markdown("### 🎯 Score de Risque Global")
            
            # Calcul d'un score de risque simplifié
            risk_score = 0
            if indicators.get('DD', 0) < 2: risk_score += 2
            elif indicators.get('DD', 0) < 3: risk_score += 1
            
            if indicators.get('PD', 0) > 0.05: risk_score += 2
            elif indicators.get('PD', 0) > 0.01: risk_score += 1
            
            if indicators.get('spread', 0) > 0.05: risk_score += 2
            elif indicators.get('spread', 0) > 0.02: risk_score += 1
            
            # Affichage du score de risque
            risk_col1, risk_col2, risk_col3 = st.columns([1, 2, 1])
            with risk_col2:
                if risk_score >= 4:
                    risk_status = "❌ RISQUE ÉLEVÉ"
                    risk_color = "#f44336"
                    risk_bg = "#ffebee"
                elif risk_score >= 2:
                    risk_status = "⚠️ RISQUE MODÉRÉ" 
                    risk_color = "#ff9800"
                    risk_bg = "#fff3e0"
                else:
                    risk_status = "✅ RISQUE FAIBLE"
                    risk_color = "#4caf50"
                    risk_bg = "#e8f5e8"
                
                st.markdown(f"""
                <div style="
                    background: {risk_bg};
                    border: 2px solid {risk_color};
                    border-radius: 15px;
                    padding: 25px;
                    text-align: center;
                    margin: 20px 0;
                ">
                    <div style="font-size: 2em; margin-bottom: 10px; color: {risk_color};">
                        {risk_status}
                    </div>
                    <div style="color: #666; font-size: 1.1em;">
                        Score de risque : {risk_score}/6
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            # === ANALYSE DÉTAILLÉE ===
            st.markdown("### 📖 Analyse Détaillée des Résultats")
            
            for i, note in enumerate(notes, 1):
                with st.container():
                    # Couleur alternée pour les notes
                    bg_color = "#f8f9fa" if i % 2 == 0 else "#ffffff"
                    border_color = "#e9ecef" if i % 2 == 0 else "#dee2e6"
                    
                    st.markdown(f"""
                    <div style="
                        background: {bg_color};
                        border-left: 4px solid #1f77b4;
                        padding: 20px;
                        margin: 10px 0;
                        border-radius: 8px;
                        border: 1px solid {border_color};
                    ">
                        <div style="display: flex; align-items: start;">
                            <div style="
                                background: #1f77b4;
                                color: white;
                                width: 30px;
                                height: 30px;
                                border-radius: 50%;
                                display: flex;
                                align-items: center;
                                justify-content: center;
                                font-weight: bold;
                                margin-right: 15px;
                                flex-shrink: 0;
                            ">
                                {i}
                            </div>
                            <div style="flex-grow: 1;">
                                {note}
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            
            # === RÉSUMÉ SYNTHÉTIQUE ===
            st.markdown("---")
            st.markdown("### 📊 Synthèse des Indicateurs Clés")
            
            summary_col1, summary_col2, summary_col3 = st.columns(3)
            
            with summary_col1:
                dd = indicators.get('DD', 0)
                st.markdown("""
                <div style="text-align: center; padding: 20px; background: #f8f9fa; border-radius: 10px;">
                    <div style="font-size: 2em; margin-bottom: 10px;">🛡️</div>
                    <h4 style="color: #333; margin-bottom: 10px;">Distance to Default</h4>
                """, unsafe_allow_html=True)
                
                if dd == "N/A" or dd is None:
                    st.info("**Valeur :** Donnée non disponible")
                elif dd > 3:
                    st.success("**Niveau :** ✅ Élevée")
                    st.metric("Valeur", f"{dd:.2f}", "Sécurité")
                elif dd > 2:
                    st.warning("**Niveau :** ⚠️ Moyenne") 
                    st.metric("Valeur", f"{dd:.2f}", "Attention")
                else:
                    st.error("**Niveau :** ❌ Faible")
                    st.metric("Valeur", f"{dd:.2f}", "Risque")
            
            with summary_col2:
                pd_val = indicators.get('PD', 0)
                st.markdown("""
                <div style="text-align: center; padding: 20px; background: #f8f9fa; border-radius: 10px;">
                    <div style="font-size: 2em; margin-bottom: 10px;">📉</div>
                    <h4 style="color: #333; margin-bottom: 10px;">Probabilité Défaut</h4>
                """, unsafe_allow_html=True)
                
                if pd_val == "N/A" or pd_val is None:
                    st.info("**Valeur :** Donnée non disponible")
                elif pd_val < 0.01:
                    st.success("**Niveau :** ✅ Très faible")
                    st.metric("Valeur", f"{pd_val:.2%}", "Stable")
                elif pd_val < 0.05:
                    st.warning("**Niveau :** ⚠️ Modérée")
                    st.metric("Valeur", f"{pd_val:.2%}", "Surveillance")
                else:
                    st.error("**Niveau :** ❌ Élevée")
                    st.metric("Valeur", f"{pd_val:.2%}", "Alerte")
            
            with summary_col3:
                spread = indicators.get('spread', 0)
                st.markdown("""
                <div style="text-align: center; padding: 20px; background: #f8f9fa; border-radius: 10px;">
                    <div style="font-size: 2em; margin-bottom: 10px;">💸</div>
                    <h4 style="color: #333; margin-bottom: 10px;">Spread Crédit</h4>
                """, unsafe_allow_html=True)
                
                if spread == "N/A" or spread is None:
                    st.info("**Valeur :** Donnée non disponible")
                elif spread < 0.02:
                    st.success("**Niveau :** ✅ Faible")
                    st.metric("Valeur", f"{spread:.2%}", "Compétitif")
                elif spread < 0.05:
                    st.warning("**Niveau :** ⚠️ Modéré")
                    st.metric("Valeur", f"{spread:.2%}", "Élevé")
                else:
                    st.error("**Niveau :** ❌ Élevé")
                    st.metric("Valeur", f"{spread:.2%}", "Très élevé")

            # === RECOMMANDATIONS STRATÉGIQUES ===
            st.markdown("---")
            st.markdown("### 💡 Recommandations Stratégiques")
            
            # CORRECTION : Utiliser un nom différent pour éviter le conflit
            strategic_recommendations = []
            
            # Génération de recommandations basées sur le score de risque
            if risk_score >= 4:
                strategic_recommendations = [
                    "🔍 **Surveillance renforcée** : Mettre en place un monitoring hebdomadaire des indicateurs",
                    "🛡️ **Réduction du risque** : Envisager des opérations de restructuration de dette",
                    "📊 **Analyse approfondie** : Réaliser une analyse de sensibilité des paramètres clés",
                    "🚨 **Plan d'urgence** : Préparer un plan de contingence en cas de détérioration"
                ]
            elif risk_score >= 2:
                strategic_recommendations = [
                    "📈 **Monitoring standard** : Surveillance mensuelle des indicateurs de risque",
                    "⚖️ **Optimisation** : Évaluer les opportunités d'optimisation de la structure capitalistique", 
                    "🔔 **Alertes** : Mettre en place des seuils d'alerte sur la PD et le spread",
                    "📋 **Reporting** : Intégrer ces indicateurs dans le reporting régulier"
                ]
            else:
                strategic_recommendations = [
                    "✅ **Position favorable** : Maintenir la stratégie actuelle",
                    "📊 **Surveillance normale** : Revue trimestrielle des indicateurs",
                    "🎯 **Opportunités** : Explorer les opportunités de croissance dans ce contexte favorable",
                    "📈 **Optimisation** : Poursuivre l'optimisation de la structure financière"
                ]
            
            # Affichage des recommandations
            for i, rec in enumerate(strategic_recommendations, 1):
                st.markdown(f"""
                <div style="
                    background: {'#e8f5e8' if risk_score < 2 else '#fff3e0' if risk_score < 4 else '#ffebee'};
                    border-left: 4px solid {'#4caf50' if risk_score < 2 else '#ff9800' if risk_score < 4 else '#f44336'};
                    padding: 15px;
                    margin: 8px 0;
                    border-radius: 8px;
                ">
                    <strong>{rec}</strong>
                </div>
                """, unsafe_allow_html=True)

            # === BOUTONS DE NAVIGATION ===
            st.markdown("---")
            nav_col1, nav_col2 = st.columns(2)
            
            with nav_col1:
                if st.button("📊 Revoir les Visualisations", use_container_width=True, key="nav_analysis_to_viz"):
                    st.info("👆 **Action :** Sélectionnez l'onglet **📊 Visualisations Avancées** pour revoir les graphiques")
            
            with nav_col2:
                if st.button("📋 Générer Rapport Complet", use_container_width=True, key="nav_analysis_to_report"):
                    st.info("👆 **Action :** Sélectionnez l'onglet **📄 Rapport & Recommandations** pour le rapport final")
                    
        except Exception as e:
            st.error(f"""
            ❌ **Erreur lors de l'analyse**
            
            **Détails :** {e}
            
            💡 **Solutions :**
            - Vérifiez la cohérence des données d'entrée
            - Relancez le calcul des indicateurs
            - Contactez le support si le problème persiste
            """)

with tab6:
    st.markdown('<div id="rapport"></div>', unsafe_allow_html=True)
    

    st.header("📄 Rapport & Recommandations")

    
    if "indicators" not in st.session_state or not st.session_state["indicators"]:
        st.info("""
        📋 **Rapport en attente** 
        
        Le rapport complet sera généré automatiquement après l'analyse des indicateurs.
        
        **Pour commencer :**
        1. 📥 Importez les données dans l'onglet **Sourcing des Données**
        2. ⚙️ Lancez l'analyse dans l'onglet **Modélisation & Calculs**
        3. 📊 Visualisez les résultats
        4. 📄 Générez votre rapport ici
        
        👉 [Commencer l'analyse](#donnees)
        """)
    else:
        try:
            # === KPIs RAPIDES ===
            has_kpis = display_quick_kpis()
            
            # === CALCUL DES RECOMMANDATIONS ===
            st.markdown("### 💡 Recommandations Stratégiques")
            
            with st.spinner("🎯 Génération des recommandations en cours..."):
                recs = recommendations(st.session_state["indicators"])
                st.session_state["recs"] = recs
            
            params = st.session_state.get("inputs", {})
            ticker_or_name = params.get("ticker", "Entreprise")
            interpretations = st.session_state.get("interpretations", [])
            
            if recs:
                # Affichage des recommandations avec design amélioré
                for i, rec in enumerate(recs, 1):
                    # Détermination de la couleur selon la priorité
                    if any(keyword in rec.lower() for keyword in ['urgence', 'immédiat', 'critique', 'renforcée']):
                        border_color = "#f44336"
                        bg_color = "#ffebee"
                    elif any(keyword in rec.lower() for keyword in ['recommande', 'envisager', 'surveillance']):
                        border_color = "#ff9800"
                        bg_color = "#fff3e0"
                    else:
                        border_color = "#4caf50"
                        bg_color = "#e8f5e8"
                    
                    st.markdown(f"""
                    <div style="
                        background: {bg_color};
                        border-left: 4px solid {border_color};
                        padding: 15px;
                        margin: 10px 0;
                        border-radius: 8px;
                        border: 1px solid #e0e0e0;
                    ">
                        <div style="display: flex; align-items: start;">
                            <div style="
                                background: {border_color};
                                color: white;
                                width: 25px;
                                height: 25px;
                                border-radius: 50%;
                                display: flex;
                                align-items: center;
                                justify-content: center;
                                font-weight: bold;
                                margin-right: 12px;
                                flex-shrink: 0;
                                font-size: 0.9em;
                            ">
                                {i}
                            </div>
                            <div style="flex-grow: 1;">
                                {rec}
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.warning("""
                ⚠️ **Aucune recommandation générée**
                
                Cela peut arriver si les données d'entrée sont incomplètes ou si l'analyse n'a pas pu être finalisée.
                """)
            
            # === GÉNÉRATION DU RAPPORT ===
            st.markdown("---")
            st.markdown("### 📄 Génération du Rapport Complet")
            
            # Sélection du format avec design amélioré
            format_col1, format_col2, format_col3 = st.columns([2, 1, 1])
            
            with format_col1:
                report_format = st.radio(
                    "**Format du rapport**",
                    ["📊 PDF Professionnel", "📝 Markdown Simple"],
                    horizontal=True,
                    help="Choisissez le format de téléchargement du rapport"
                )
            
            with format_col2:
                st.metric("📋 Contenu", f"{len(recs)} recs")
            
            with format_col3:
                st.metric("📊 Données", f"{len(st.session_state['indicators'])} ind.")
            
            # Bouton de génération principal
            generate_col1, generate_col2, generate_col3 = st.columns([1, 2, 1])
            with generate_col2:
                if st.button("🚀 **Générer le Rapport Complet**", 
                           type="primary", 
                           use_container_width=True,
                           key="generate_report"):
                    
                    with st.spinner("📋 Génération du rapport en cours..."):
                        try:
                            # Préparation des paramètres complets
                            full_params = params | {
                                "V": st.session_state["estimate"]["V"], 
                                "sigma_A": st.session_state["estimate"]["sigma_A"]
                            }
                            
                            if report_format == "📊 PDF Professionnel":
                                # Génération du PDF professionnel
                                pdf_content = build_report_pdf(
                                    ticker_or_name, 
                                    full_params,
                                    st.session_state["indicators"],
                                    interpretations,
                                    recs
                                )
                                
                                # Téléchargement PDF
                                st.download_button(
                                    label="📥 Télécharger le Rapport PDF",
                                    data=pdf_content,
                                    file_name=f"rapport_mertonrisk_{ticker_or_name}.pdf",
                                    mime="application/pdf",
                                    use_container_width=True,
                                    key="download_pdf"
                                )
                                
                                st.success("""
                                ✅ **Rapport PDF généré avec succès !**
                                
                                **Caractéristiques :**
                                - Mise en page professionnelle
                                - Tableaux formatés
                                - Recommandations priorisées
                                - Design corporate
                                """)
                                
                            else:
                                # Génération Markdown
                                md_content = build_report_md(
                                    ticker_or_name, 
                                    full_params,
                                    st.session_state["indicators"],
                                    interpretations,
                                    recs
                                )
                                
                                # Téléchargement Markdown
                                st.download_button(
                                    label="📥 Télécharger le Rapport Markdown",
                                    data=md_content,
                                    file_name=f"rapport_mertonrisk_{ticker_or_name}.md",
                                    mime="text/markdown",
                                    use_container_width=True,
                                    key="download_md"
                                )
                                
                                st.success("""
                                ✅ **Rapport Markdown généré avec succès !**
                                
                                **Caractéristiques :**
                                - Format texte simple
                                - Compatible avec tous les éditeurs
                                - Structure claire et lisible
                                """)
                            
                        except Exception as e:
                            st.error(f"""
                            ❌ **Erreur lors de la génération du rapport**
                            
                            **Détails :** {e}
                            
                            💡 **Solutions :**
                            - Vérifiez que toutes les données sont disponibles
                            - Relancez l'analyse complète
                            - Contactez le support si le problème persiste
                            """)
            
            # === APERÇU ET STATISTIQUES ===
            st.markdown("---")
            
            # Statistiques du rapport
            st.markdown("### 📊 Aperçu du Contenu")
            
            stats_col1, stats_col2, stats_col3, stats_col4, stats_col5 = st.columns(5)
            
            with stats_col1:
                st.metric("Entreprise", ticker_or_name)
            
            with stats_col2:
                st.metric("Paramètres", len(params))
            
            with stats_col3:
                st.metric("Indicateurs", len(st.session_state["indicators"]))
            
            with stats_col4:
                st.metric("Analyses", len(interpretations))
            
            with stats_col5:
                st.metric("Recommandations", len(recs))
            
            # Score de risque résumé
            st.markdown("#### 🎯 Résumé du Risque")
            indicators = st.session_state["indicators"]
            
            risk_col1, risk_col2, risk_col3 = st.columns(3)
            
            with risk_col1:
                dd = indicators.get('DD', 0)
                if dd > 3:
                    st.success("**Distance to Default** : ✅ Élevée")
                elif dd > 2:
                    st.warning("**Distance to Default** : ⚠️ Moyenne")
                else:
                    st.error("**Distance to Default** : ❌ Faible")
            
            with risk_col2:
                pd_val = indicators.get('PD', 0)
                if pd_val < 0.01:
                    st.success("**Probabilité Défaut** : ✅ Très faible")
                elif pd_val < 0.05:
                    st.warning("**Probabilité Défaut** : ⚠️ Modérée")
                else:
                    st.error("**Probabilité Défaut** : ❌ Élevée")
            
            with risk_col3:
                spread = indicators.get('spread', 0)
                if spread < 0.02:
                    st.success("**Spread Crédit** : ✅ Faible")
                elif spread < 0.05:
                    st.warning("**Spread Crédit** : ⚠️ Modéré")
                else:
                    st.error("**Spread Crédit** : ❌ Élevé")
            
            # Aperçu du rapport en expander
            with st.expander("👁️ **Aperçu détaillé du rapport**", expanded=False):
                try:
                    # Génération d'un aperçu markdown
                    preview_md = build_report_md(
                        ticker_or_name, 
                        params | {"V": st.session_state["estimate"]["V"], "sigma_A": st.session_state["estimate"]["sigma_A"]},
                        st.session_state["indicators"],
                        interpretations,
                        recs
                    )
                    st.markdown(preview_md)
                except Exception as e:
                    st.error(f"Impossible de générer l'aperçu : {e}")
            
            # === INSTRUCTIONS FINALES ===
            st.markdown("---")
            st.success("""
            🎉 **Analyse terminée avec succès !**
            
            **Prochaines étapes recommandées :**
            1. 📥 **Téléchargez** le rapport pour archivage
            2. 🔍 **Partagez** les résultats avec votre équipe
            3. 📈 **Planifiez** le suivi des indicateurs
            4. 🎯 **Implémentez** les recommandations stratégiques
            
            *Votre analyse MertonRisk est maintenant complète et prête pour la prise de décision.*
            """)
                        
        except Exception as e:
            st.error(f"""
            ❌ **Erreur lors de la préparation du rapport**
            
            **Détails :** {e}
            
            💡 **Vérifiez :**
            - La complétude des données d'entrée
            - La convergence de l'estimation Merton
            - La disponibilité de tous les indicateurs
            
            🔧 **Solution :** Relancez l'analyse complète depuis le début
            """)

with tab7:
    st.markdown("<h2 style='text-align: center; color: #1f77b4; margin-bottom: 20px;'>👤 Portfolio — Mohamed BAK</h2>", unsafe_allow_html=True)
    st.markdown("---")

    # --- En-tête avec photo et infos personnelles ---
    col1, col2 = st.columns([1, 3])
    with col1:
        st.image("file/image_Mohamed_BAK.png", width=180, caption="Mohamed BAK", use_container_width=True)
    
    with col2:
        # Logo de la distribution
        try:
            st.image("file/logo.png", width=150, caption="FinBAK applications")
        except:
            st.markdown("### **MertonRisk Analytics**")
        
        st.markdown("""
        ### **Mohamed BAK**
        📍 **Agadir, Maroc**  
        📞 **+212 660 049 310**  
        ✉️ **[ahmedamb2001@gmail.com](mailto:ahmedamb2001@gmail.com)**
        """)

        # Badges LinkedIn et GitHub
        st.markdown("""
        <div style='margin-top: 15px;'>
            <a href='https://www.linkedin.com/in/mohamed-bak-006893245/' target='_blank' style='margin-right: 10px;'>
                <img src='https://img.shields.io/badge/LinkedIn-Profile-blue?logo=linkedin&style=for-the-badge' alt='LinkedIn' style='height: 28px;'>
            </a>
            <a href='https://github.com/Mohamed-bak' target='_blank'>
                <img src='https://img.shields.io/badge/GitHub-Profile-black?logo=github&style=for-the-badge' alt='GitHub' style='height: 28px;'>
            </a>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # --- Formation & centres d'intérêt ---
    st.markdown("### 🎓 Formation et Centres d'Intérêt")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### 📚 Formation Actuelle
        **Élève-ingénieur** à l'**ENSA d'Agadir**  
        *2023 – En cours*  
        Spécialité : **Finance et Ingénierie Décisionnelle**
        
        #### 🎯 Domaines de Passion
        - **Finance quantitative**  
        - **Modélisation mathématique**  
        - **Analyse de données financières**
        """)
    
    with col2:
        st.markdown("""
        #### 🚀 Distribution d'Applications
        **MertonRisk Analytics** - Suite d'applications quantitatives
        - Applications Finance Quantitative
        - Applications Mathématiques Avancées  
        - Outils d'analyse et de modélisation
        - Solutions sur mesure pour professionnels
        """)

    st.markdown("---")

    # --- Timeline académique stylisée ---
    st.markdown("### 📅 Parcours Académique")
    
    timeline_data = [
        {
            "période": "2023 – En cours",
            "formation": "Cycle Ingénieur",
            "établissement": "ENSA Agadir",
            "spécialité": "Finance et Ingénierie Décisionnelle",
            "icône": "🎓"
        },
        {
            "période": "2022 – 2023", 
            "formation": "Licence en Éducation – Mathématiques",
            "établissement": "ESEF Béni Mellal",
            "spécialité": "Mathématiques et Pédagogie",
            "icône": "📚"
        },
        {
            "période": "2020 – 2021",
            "formation": "Bac Libre – Sciences Physiques", 
            "établissement": "AREF Souss-Massa",
            "spécialité": "Sciences Physiques et Chimie",
            "icône": "🔬"
        },
        {
            "période": "2019 – 2020",
            "formation": "Bac Pro – Sciences Mathématiques B",
            "établissement": "Lycée Technique",
            "spécialité": "Mathématiques et Sciences",
            "icône": "🧮"
        }
    ]

    for i, item in enumerate(timeline_data):
        with st.container():
            col1, col2, col3 = st.columns([1, 8, 2])
            with col1:
                st.markdown(f"<h3 style='text-align: center; color: #ff6b6b;'>{item['icône']}</h3>", unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                **{item['formation']}**  
                *{item['établissement']}*  
                {item['spécialité']}
                """)
            with col3:
                st.markdown(f"<div style='text-align: right; color: #666;'>{item['période']}</div>", unsafe_allow_html=True)
            
            if i < len(timeline_data) - 1:
                st.markdown("<div style='border-left: 2px solid #e0e0e0; height: 20px; margin-left: 45px;'></div>", unsafe_allow_html=True)

    st.markdown("---")

    # --- Compétences techniques ---
    st.markdown("### 🛠️ Compétences Techniques")
    
    tech_col1, tech_col2, tech_col3 = st.columns(3)
    
    with tech_col1:
        st.markdown("""
        #### 💹 Finance Quantitative
        - Modèle de Merton
        - Value-at-Risk (VaR)
        - Stress testing
        - Pricing d'options
        - Scoring de crédit
        """)
    
    with tech_col2:
        st.markdown("""
        #### 🐍 Data Science
        - Python (Avancé)
        - Pandas, NumPy
        - Scikit-learn
        - Streamlit
        - Analyse statistique
        """)
    
    with tech_col3:
        st.markdown("""
        #### 📊 Assurance & Gestion
        - Tarification assurance non-vie
        - Provisionnement
        - Gestion de portefeuille
        - Optimisation financière
        """)

    # --- Compétences mathématiques ---
    st.markdown("#### 🧮 Compétences Mathématiques Avancées")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **Calcul Matriciel & Algèbre Linéaire**
        - Décomposition matricielle
        - Calcul de déterminants
        - Systèmes d'équations
        - Valeurs propres
        """)
    
    with col2:
        st.markdown("""
        **Analyse Numérique**
        - Résolution d'équations linéaires
        - Équations non-linéaires
        - Méthodes itératives
        - Optimisation numérique
        """)

    st.markdown("---")

    # --- PROJETS & RÉALISATIONS AMÉLIORÉE ---
    st.markdown("### 🚀 Distribution d'Applications - FinBAK applications")
    
    # Header de la distribution
    col1, col2 = st.columns([1, 4])
    with col1:
        try:
            st.image("file/logo.png", width=100, use_container_width=True)
        except:
            st.markdown("#### 🎯")
    with col2:
        st.markdown("""
        **Suite complète d'applications quantitatives et mathématiques**  
        *Développement professionnel d'outils spécialisés pour la finance et les mathématiques appliquées*
        """)
    
    st.markdown("---")

    # --- APPLICATIONS FINANCE QUANTITATIVE ---
    st.markdown("#### 💰 Applications Finance Quantitative")
    
    finance_col1, finance_col2 = st.columns(2)
    
    with finance_col1:
        # MertonRisk - Application Principale
        with st.expander("🏆 **MertonRisk - Modélisation du Risque de Crédit**", expanded=True):
            st.markdown("""
            **🌟 Application Phare de la Suite**
            
            **Description :** Application complète de modélisation du risque de crédit basée sur le modèle de Merton
            
            **🚀 Fonctionnalités Avancées :**
            - Estimation robuste V & σₐ via Newton-Raphson
            - Calcul Distance to Default et probabilité de défaut
            - Visualisations interactives des indicateurs de risque
            - Génération automatique de rapports PDF/Markdown
            - Fallback pseudo-inverse pour convergence garantie
            
            **🛠 Stack Technique :** Python, Streamlit, NumPy, SciPy, Matplotlib, ReportLab
            
            **🎯 Applications :** Banques, Sociétés de gestion, Institutions financières
            """)
        
        # Pricing d'Options
        with st.expander("📈 **OptionPricer - Pricing d'Options Financières**"):
            st.markdown("""
            **Modèles de Pricing Avancés :**
            - 🎯 **Black-Scholes-Merton** : Options européennes
            - 🔢 **Arbres Binomiaux** : Options américaines/exotiques
            - 🎲 **Monte Carlo** : Options path-dependent
            - 📊 **Grecques** : Delta, Gamma, Vega, Theta, Rho
            
            **Fonctionnalités :**
            - Volatilité implicite
            - Courbes de payoff interactives
            - Sensibilité aux paramètres
            - Backtesting stratégies
            """)
    
    with finance_col2:
        # Scoring de Crédit
        with st.expander("🎯 **CreditScorer - Modèles de Scoring**"):
            st.markdown("""
            **Approches Statistiques Avancées :**
            - 📉 **Régression Logistique** : Score probability default
            - 🎯 **Analyse Discriminante** : Classification risque
            - 🤖 **Machine Learning** : Random Forest, XGBoost
            - 📊 **Validation Modèle** : ROC, AUC, KS test
            
            **Applications :**
            - Scoring entreprise/particulier
            - Détection early warning
            - Calibration PD/LGD/EAD
            - Conformité Bâle III/IV
            """)
        
        # Gestion de Portefeuille
        with st.expander("📊 **PortfolioOptimizer - Gestion Quantitative**"):
            st.markdown("""
            **Optimisation Moderne :**
            - 🎯 **Markowitz** : Frontière efficiente
            - 🔧 **Black-Litterman** : Vues subjectives
            - ⚡ **Risk Parity** : Allocation risque
            - 🛡️ **CVaR Optimization** : Risk management
            
            **Fonctionnalités :**
            - Simulation Monte Carlo
            - Backtesting stratégies
            - Analyse performance risk-adjusted
            - Rapports réglementaires
            """)
        
        # Assurance Non-Vie
        with st.expander("🏥 **ActuarialSuite - Tarification & Provisionnement**"):
            st.markdown("""
            **Méthodes Actuarielles :**
            - 📊 **Chain Ladder** : Provisionnement IBNR
            - 🎯 **Bornhuetter-Ferguson** : Approche bayésienne
            - 📈 **GLM** : Tarification segmentation
            - 🔍 **Stress Testing** : Scenarios défavorables
            
            **Applications :**
            - Tarification assurance auto/habitation
            - Provisionnement sinistres
            - Calcul prime pure/commmerciale
            - Solvabilité II
            """)

    st.markdown("---")

    # --- APPLICATIONS MATHÉMATIQUES AVANCÉES ---
    st.markdown("#### 🧮 Applications Mathématiques Avancées")
    
    math_col1, math_col2 = st.columns(2)
    
    with math_col1:
        # Solveur d'Équations
        with st.expander("🔢 **EquationSolver - Résolution Numérique**", expanded=True):
            st.markdown("""
            **Systèmes Linéaires :**
            - ⚡ **Gauss & Gauss-Jordan** : Elimination
            - 🏗️ **Décomposition LU** : Factorisation
            - 🔺 **Cholesky** : Matrices définies positives
            - 📏 **Conditionnement** : Analyse stabilité
            
            **Équations Non-Linéaires :**
            - 🎯 **Newton-Raphson** : Convergence quadratique
            - 🔄 **Point Fixe** : Méthodes itératives
            - 📐 **Sécante & Regula Falsi** : Sans dérivée
            - 🎲 **Méthodes Hybrides** : Robustesse
            
            **Applications :**
            - Ingénierie financière
            - Simulation scientifique
            - Optimisation contrainte
            """)
        
        # Algèbre Linéaire
        with st.expander("📐 **LinearAlgebra Pro - Calcul Matriciel**"):
            st.markdown("""
            **Décompositions Avancées :**
            - 🎯 **SVD** : Valeurs singulières
            - 🔷 **Valeurs Propres** : Diagonalisation
            - 📊 **Déterminants** : Calcul complexe
            - 🏗️ **Rang & Noyau** : Analyse structurelle
            
            **Applications :**
            - PCA & Analyse factorielle
            - Moindres carrés
            - Compression données
            - Réduction dimension
            """)
    
    with math_col2:
        # Optimisation
        with st.expander("📈 **OptimizationLab - Optimisation Numérique**"):
            st.markdown("""
            **Algorithmes d'Optimisation :**
            - 🎯 **Gradient Descent** : Descente gradient
            - 🔍 **Newton Method** : Hessienne
            - 🐝 **Evolutionary Algorithms** : Méta-heuristiques
            - 🎲 **Simulated Annealing** : Recuit simulé
            
            **Problèmes Spécialisés :**
            - Programmation linéaire
            - Optimisation quadratique
            - Problèmes contraints
            - Multi-objectif
            """)
        
        # Calcul Scientifique
        with st.expander("🔬 **ScientificCompute - Calcul Haute Performance**"):
            st.markdown("""
            **Méthodes Numériques :**
            - 📊 **Intégration Numérique** : Simpson, Romberg
            - 📈 **Dérivation Numérique** : Différences finies
            - 🎯 **EDO/EDP** : Runge-Kutta, éléments finis
            - 🎲 **Monte Carlo** : Intégration stochastique
            
            **Applications :**
            - Physique computationnelle
            - Finance quantitative
            - Ingénierie numérique
            - Recherche scientifique
            """)

    st.markdown("---")

    # --- AUTRES PROJETS & OUTILS ---
    st.markdown("#### 🛠️ Outils & Projets Académiques")
    
    with st.expander("📚 **Projets de Recherche & Développement**"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **🎓 Projets Académiques :**
            - **Séries Temporelles** : ARIMA, GARCH, modèles volatilité
            - **Machine Learning** : Réseaux neurones, SVM, clustering
            - **Statistiques Bayesiennes** : MCMC, modèles hiérarchiques
            - **Processus Stochastiques** : Mouvement brownien, sauts
            """)
        
        with col2:
            st.markdown("""
            **🔧 Outils Développés :**
            - **DataViz Pro** : Visualisation données financières
            - **RiskDashboard** : Tableau de bord risque
            - **ReportGenerator** : Génération rapports automatiques
            - **APIFinance** : Interface données marché
            """)
    
    # --- FEATURES DE LA DISTRIBUTION ---
    st.markdown("---")
    st.markdown("#### 🌟 Features de la Distribution MertonRisk Analytics")
    
    features_col1, features_col2, features_col3 = st.columns(3)
    
    with features_col1:
        st.markdown("""
        **🎯 Professionnalisme**
        - Code production-ready
        - Documentation complète
        - Tests unitaires
        - Gestion erreurs robuste
        """)
    
    with features_col2:
        st.markdown("""
        **� Performance**
        - Algorithmes optimisés
        - Calcul parallèle
        - Grosse volumétrie
        - Temps réel
        """)
    
    with features_col3:
        st.markdown("""
        **💡 Innovation**
        - Méthodes avancées
        - Fallback intelligents
        - UI/UX soignée
        - Rapports professionnels
        """)

    # --- Centres d'intérêt professionnels ---
    st.markdown("---")
    st.markdown("### ❤️ Centres d'Intérêt Professionnels")
    
    interest_col1, interest_col2 = st.columns(2)
    
    with interest_col1:
        st.markdown("""
        #### 🎯 Finance Quantitative
        - Modélisation des produits dérivés
        - Gestion quantitative du risque
        - Algorithmes de trading
        - Analyse factorielle
        """)
    
    with interest_col2:
        st.markdown("""
        #### 🧩 Mathématiques Appliquées  
        - Analyse numérique et optimisation
        - Processus stochastiques
        - Statistiques bayésiennes
        - Machine Learning mathématique
        """)

    # --- Contact & Disponibilité ---
    st.markdown("---")
    st.markdown("### 📞 Contact & Collaboration")
    
    contact_col1, contact_col2, contact_col3 = st.columns(3)
    
    with contact_col1:
        st.markdown("""
        **📧 Email**  
        [ahmedamb2001@gmail.com](mailto:ahmedamb2001@gmail.com)
        """)
    
    with contact_col2:
        st.markdown("""
        **💼 LinkedIn**  
        [Mohamed BAK](https://www.linkedin.com/in/mohamed-bak-006893245/)
        """)
    
    with contact_col3:
        st.markdown("""
        **🐙 GitHub**  
        [Mohamed-bak](https://github.com/Mohamed-bak)
        """)
    
    st.markdown("""
    <div style='background-color: #f0f2f6; padding: 20px; border-radius: 10px; margin-top: 20px;'>
        <h4 style='color: #1f77b4; margin-bottom: 10px;'>💡 Disponible pour</h4>
        <p><strong>Stages en finance quantitative • Développement applications financières • Projets recherche • Collaboration mathématiques appliquées • Consulting quantitatif</strong></p>
        <p><em>Distribution professionnelle d'applications quantitatives sur mesure pour institutions financières, fonds d'investissement, et sociétés de gestion.</em></p>
    </div>
    """, unsafe_allow_html=True)

    

# Sidebar avec informations générales 
with st.sidebar:
    # En-tête avec logo et titre
    col1, col2 = st.columns([1, 3])
    with col1:
        try:
            st.image("file/logo.png", width=150)  # Agrandi de 50 à 80
        except:
            st.markdown("🎯")
    with col2:
        st.markdown("""
        <div style='margin-left: 10px;'>
            <h3 style='color: #1f77b4; margin-bottom: 2px;'>⚡MertonRisk</h3>
            <p style='color: #666; font-size: 0.8em; margin: 0;'>Risk Analytics</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Section À propos condensée
    st.markdown("""
    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 15px; border-radius: 10px; color: white; margin-bottom: 20px;'>
        <h4 style='color: white; margin: 0 0 10px 0;'> À propos</h4>
        <p style='font-size: 0.85em; margin: 0; line-height: 1.4;'>
        Application professionnelle d'évaluation du risque de crédit basée sur le <strong>modèle de Merton (1974)</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Section Statut minimisée mais claire
    with st.expander("📈 **STATUT**", expanded=True):
        if "estimate" in st.session_state:
            est = st.session_state["estimate"]
            
            # Statut de convergence ultra-simple
            if est.get("converged", False):
                st.success("✅ Analyse terminée")
            else:
                st.warning("🔄 Analyse en cours")
            
            # Indicateurs clés seulement
            if "indicators" in st.session_state:
                inds = st.session_state["indicators"]
                
                # Distance to Default
                dd = inds.get('DD', 0)
                if dd > 2.5:
                    st.metric("Distance Default", f"{dd:.2f}", delta="Sûr")
                elif dd > 1.5:
                    st.metric("Distance Default", f"{dd:.2f}", delta="Moyen")
                else:
                    st.metric("Distance Default", f"{dd:.2f}", delta="Risqué")
                
                # Probabilité de Défaut
                pd = inds.get('PD', 0)
                if pd < 0.02:
                    st.metric("Prob. Défaut", f"{pd:.2%}", delta="Faible")
                elif pd < 0.05:
                    st.metric("Prob. Défaut", f"{pd:.2%}", delta="Moyenne")
                else:
                    st.metric("Prob. Défaut", f"{pd:.2%}", delta="Élevée")
        
        else:
            st.info("📥 Charger les données pour commencer")
    
    st.markdown("---")
    
    # Section Développeur minimisée
    with st.expander("👤 **DÉVELOPPEUR**", expanded=False):
        st.markdown("""
        **Mohamed BAK**  
        Élève-Ingénieur ENSA Agadir  
        *Finance Quantitative*
        
        📧 [Contact](mailto:ahmedamb2001@gmail.com)
        """)
    
    # Footer simple
    st.markdown("""
    <div style='text-align: center; margin-top: 20px; padding: 15px; background: #f8f9fa; border-radius: 10px;'>
        <p style='color: #666; font-size: 0.75em; margin: 0 0 5px 0;'>
        <strong>MertonRisk Analytics</strong>
        </p>
        <p style='color: #888; font-size: 0.7em; margin: 0;'>
        © 2025 — Développé par Mohamed BAK
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
    <div style='text-align: center; margin-top: 20px; padding: 15px; background: #f8f9fa; border-radius: 10px;'>
        <p style='color: #666; font-size: 0.75em; margin: 0 0 5px 0;'>
        <strong>MertonRisk Analytics</strong>
        </p>
        <p style='color: #888; font-size: 0.7em; margin: 0;'>
        © 2025 — Développé par Mohamed BAK
        </p>
    </div>
    """, unsafe_allow_html=True)     





