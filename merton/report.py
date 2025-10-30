from datetime import datetime
import io
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

class ProfessionalReportBuilder:
    """Classe pour générer des rapports PDF professionnels"""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Configure les styles personnalisés pour le rapport"""
        
        # Style pour le titre principal
        self.title_style = ParagraphStyle(
            'MainTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2C3E50'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold',
            leading=28
        )
        
        # Style pour les sections principales
        self.section_style = ParagraphStyle(
            'SectionTitle',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#34495E'),
            spaceAfter=15,
            spaceBefore=25,
            fontName='Helvetica-Bold',
            borderPadding=10,
            leftIndent=10,
            backColor=colors.HexColor('#ECF0F1')
        )
        
        # Style pour les sous-sections
        self.subsection_style = ParagraphStyle(
            'SubsectionTitle',
            parent=self.styles['Heading3'],
            fontSize=13,
            textColor=colors.HexColor('#2C3E50'),
            spaceAfter=10,
            spaceBefore=20,
            fontName='Helvetica-Bold'
        )
        
        # Style pour le texte normal justifié
        self.normal_style = ParagraphStyle(
            'NormalJustified',
            parent=self.styles['Normal'],
            fontSize=10,
            spaceAfter=8,
            leading=14,
            alignment=TA_JUSTIFY,
            textColor=colors.HexColor('#2C3E50')
        )
        
        # Style pour les métriques importantes
        self.highlight_style = ParagraphStyle(
            'HighlightText',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=colors.HexColor('#2980B9'),
            spaceAfter=6,
            leading=16,
            fontName='Helvetica-Bold'
        )
        
        # Style pour les notes techniques
        self.note_style = ParagraphStyle(
            'TechnicalNote',
            parent=self.styles['Normal'],
            fontSize=8,
            textColor=colors.HexColor('#7F8C8D'),
            spaceAfter=4,
            leading=12,
            fontName='Helvetica-Oblique'
        )
        
        # Style pour les citations et références
        self.quote_style = ParagraphStyle(
            'QuoteText',
            parent=self.styles['Normal'],
            fontSize=9,
            textColor=colors.HexColor('#566573'),
            leftIndent=20,
            rightIndent=20,
            spaceAfter=10,
            leading=13,
            fontName='Helvetica-Oblique'
        )

def build_report_pdf(ticker_or_name: str, params: dict, indicators: dict, interpretations: list, recs: list):
    """
    Génère un rapport PDF professionnel avec mise en forme avancée
    """
    # Initialisation du builder
    builder = ProfessionalReportBuilder()
    
    # Création du buffer pour le PDF
    buffer = io.BytesIO()
    
    # Configuration du document avec marges optimisées
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=1.5*cm,
        leftMargin=1.5*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    
    story = []
    
    # === PAGE DE COUVERTURE PROFESSIONNELLE ===
    cover_elements = []
    
    # Logo de l'application
    try:
        logo = Image("file/logo.png", width=2.5*inch, height=1.5*inch)
        logo.hAlign = 'CENTER'
        cover_elements.append(logo)
        cover_elements.append(Spacer(1, 20))
    except:
        # Fallback si le logo n'est pas trouvé
        logo_placeholder = Paragraph("<b>MERTONRISK ANALYTICS</b>", builder.title_style)
        cover_elements.append(logo_placeholder)
        cover_elements.append(Spacer(1, 22))
    
    # Titre principal élégant
    title_content = f"""
    <para align="center">
        <font size="20" color="#2C3E50"><b>ANALYSE FINANCIÈRE QUANTITATIVE</b></font><br/>
        <font size="16" color="#3498DB">Modèle Structurel de Merton</font><br/>
        <br/>
        <font size="18" color="#E74C3C">{ticker_or_name.upper()}</font>
    </para>
    """
    cover_elements.append(Paragraph(title_content, builder.title_style))
    cover_elements.append(Spacer(1, 40))
    
    # Informations de rapport
    dt = datetime.utcnow().strftime("%d/%m/%Y à %H:%M UTC")
    report_info = f"""
    <para align="center">
        <font size="11" color="#566573">
        Rapport généré le {dt}<br/>
        <br/>
        <i>Analyse quantitative du risque de crédit</i>
        </font>
    </para>
    """
    cover_elements.append(Paragraph(report_info, builder.normal_style))
    cover_elements.append(Spacer(1, 60))
    
    # Informations de contact professionnelles (sans émojis)
    contact_box = [
        ['RAPPORT', 'Analyse Quantitative du Risque de Crédit'],
        ['ANALYSTE', 'BAK Mohamed'],
        ['FORMATION', 'Élève-Ingénieur ENSA Agadir'],
        ['SPÉCIALITÉ', 'Finance & Ingénierie Décisionnelle'],
        ['CONTACT', 'ahmedamb2001@gmail.com'],
        ['TÉLÉPHONE', '+212 660 049 310'],
        ['LINKEDIN', 'linkedin.com/in/mohamed-bak-006893245']
    ]
    
    contact_table = Table(contact_box, colWidths=[1.5*inch, 3.5*inch])
    contact_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495E')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F8F9F9')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#D5DBDB')),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
    ]))
    cover_elements.append(contact_table)
    cover_elements.append(Spacer(1, 40))
    
    # Note de confidentialité stylisée
    confidentiality_note = """
    <para align="center">
        <font size="8" color="#85929E">
        <b>DOCUMENT CONFIDENTIEL</b><br/>
        <i>Ce rapport contient des informations propriétaires destinées exclusivement au destinataire.<br/>
        Toute reproduction ou diffusion non autorisée est strictement interdite.</i>
        </font>
    </para>
    """
    cover_elements.append(Paragraph(confidentiality_note, builder.note_style))
    
    # Ajout de la page de couverture
    story.extend(cover_elements)
    story.append(PageBreak())
    
    # === TABLE DES MATIÈRES AMÉLIORÉE ===
    story.append(Paragraph("TABLE DES MATIÈRES", builder.section_style))
    story.append(Spacer(1, 15))
    
    toc_items = [
        ("1. RÉSUMÉ EXÉCUTIF", "3"),
        ("2. CONTEXTE ET MÉTHODOLOGIE", "4"), 
        ("3. PARAMÈTRES D'ANALYSE", "5"),
        ("4. INDICATEURS DE RISQUE", "6"),
        ("5. ANALYSE DÉTAILLÉE", "7"),
        ("6. RECOMMANDATIONS", "8"),
        ("7. ANNEXES TECHNIQUES", "9")
    ]
    
    toc_data = [["SECTION", "PAGE"]]
    for item, page in toc_items:
        toc_data.append([item, page])
    
    toc_table = Table(toc_data, colWidths=[4*inch, 1*inch])
    toc_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498DB')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F4F6F6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#D6DBDF')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F4F6F6')])
    ]))
    story.append(toc_table)
    story.append(Spacer(1, 25))
    
    # === RÉSUMÉ EXÉCUTIF AMÉLIORÉ ===
    story.append(Paragraph("RÉSUMÉ EXÉCUTIF", builder.section_style))
    
    # Calcul du niveau de risque avec code couleur
    dd = indicators.get('DD', 0)
    pd_val = indicators.get('PD', 0)
    spread = indicators.get('spread', 0)
    
    risk_assessment = []
    if dd > 3.0 and pd_val < 0.01:
        risk_level = "FAIBLE"
        risk_color = colors.HexColor('#27AE60')
        risk_icon = "✓"
    elif dd > 2.0 and pd_val < 0.05:
        risk_level = "MODÉRÉ" 
        risk_color = colors.HexColor('#F39C12')
        risk_icon = "⚠"
    elif dd > 1.0 and pd_val < 0.10:
        risk_level = "ÉLEVÉ"
        risk_color = colors.HexColor('#E74C3C')
        risk_icon = "⚠"
    else:
        risk_level = "CRITIQUE"
        risk_color = colors.HexColor('#C0392B')
        risk_icon = "✗"
    
    # Tableau de synthèse exécutive
    exec_summary_data = [
        ['INDICATEUR', 'VALEUR', 'NIVEAU', 'INTERPRÉTATION'],
        ['Distance to Default', f"{dd:.3f}", f"{risk_icon} {risk_level}", 
         "Distance avant défaut technique"],
        ['Probabilité de Défaut', f"{pd_val:.3%}", 
         f"{'✓ Faible' if pd_val < 0.02 else '⚠ Moyenne' if pd_val < 0.05 else '✗ Élevée'}", 
         "Risque de crédit estimé"],
        ['Spread de Crédit', f"{spread:.3%}", 
         f"{'✓ Compétitif' if spread < 0.015 else '⚠ Élevé' if spread < 0.03 else '✗ Très élevé'}", 
         "Prime de risque marché"],
        ['Valeur des Actifs', f"{indicators.get('V', 0):,.0f} $", "Fondamentale", 
         "Valeur d'entreprise estimée"],
        ['Volatilité des Actifs', f"{indicators.get('sigma_A', 0):.2%}", 
         f"{'✓ Stable' if indicators.get('sigma_A', 0) < 0.3 else '⚠ Volatile'}", 
         "Risque de marché implicite"]
    ]
    
    exec_summary_table = Table(exec_summary_data, colWidths=[1.8*inch, 1.2*inch, 1.2*inch, 2.2*inch])
    exec_summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2C3E50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('ALIGN', (1, 0), (2, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F8F9F9')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#EAEDED')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8F9F9')]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    story.append(exec_summary_table)
    story.append(Spacer(1, 20))
    
    # Message de synthèse
    summary_text = f"""
    <b>Synthèse :</b> L'analyse quantitative indique un risque de crédit <b>{risk_level.lower()}</b> pour {ticker_or_name}. 
    La Distance to Default de <b>{dd:.2f}</b> et la probabilité de défaut de <b>{pd_val:.2%}</b> situent l'entreprise 
    dans la catégorie de risque {risk_level}. {recs[0] if recs else 'Une surveillance continue est recommandée.'}
    """
    story.append(Paragraph(summary_text, builder.highlight_style))
    story.append(PageBreak())
    
    # === MÉTHODOLOGIE DÉTAILLÉE ===
    story.append(Paragraph("MÉTHODOLOGIE D'ANALYSE", builder.section_style))
    
    methodology_content = """
    <b>Modèle Structurel de Merton (1974)</b><br/><br/>
    
    Ce rapport utilise le modèle pionnier de Robert Merton pour l'évaluation du risque de crédit, 
    fondé sur la théorie des options. L'approche structurelle modélise la valeur des actifs de l'entreprise 
    comme un processus stochastique et considère le défaut comme un événement survenant lorsque 
    la valeur des actifs tombe en dessous du niveau de la dette.<br/><br/>
    
    <b>Équations Fondamentales :</b><br/>
    • Valeur des actifs (V) et volatilité (σ_A) estimées par maximum de vraisemblance<br/>
    • Distance to Default : DD = [ln(V/D) + (r + σ_A²/2)T] / (σ_A√T)<br/>
    • Probabilité de Défaut : PD = N(-DD) où N est la fonction de répartition normale<br/>
    • Spread de crédit : spread = -ln(1 - PD)/T - r<br/><br/>
    
    <b>Avantages de l'Approche :</b><br/>
    • Fondement économique solide<br/>
    • Utilisation des données de marché en temps réel<br/>
    • Capture la dynamique du risque de crédit<br/>
    • Fournit une mesure forward-looking du risque<br/><br/>
    
    <b>Hypothèses Clés :</b><br/>
    • Structure de capital constante sur l'horizon d'analyse<br/>
    • Processus de diffusion géométrique brownien pour les actifs<br/>
    • Taux d'intérêt sans risque constant<br/>
    • Dette de type zéro-coupon avec échéance T<br/>
    • Marchés efficients et absence d'arbitrage
    """
    story.append(Paragraph(methodology_content, builder.normal_style))
    story.append(Spacer(1, 20))
    
    # === PARAMÈTRES D'ANALYSE ===
    story.append(Paragraph("PARAMÈTRES D'ANALYSE", builder.section_style))
    
    # Organisation des paramètres par catégorie
    market_params = []
    financial_params = []
    model_params = []
    
    for k, v in params.items():
        key_formatted = k.replace('_', ' ').title()
        if isinstance(v, float):
            if k in ['r', 'sigma_E', 'sigma_A', 'PD', 'spread']:
                value_formatted = f"{v:.3%}"
                financial_params.append([key_formatted, value_formatted])
            elif k in ['V', 'D', 'E_obs']:
                value_formatted = f"{v:,.0f} $" if v >= 1000 else f"{v:.2f}"
                financial_params.append([key_formatted, value_formatted])
            else:
                value_formatted = f"{v:.4f}"
                model_params.append([key_formatted, value_formatted])
        else:
            value_formatted = str(v)
            market_params.append([key_formatted, value_formatted])
    
    # Affichage des paramètres par catégorie
    if market_params:
        story.append(Paragraph("<b>Paramètres de Marché</b>", builder.subsection_style))
        market_table = Table([['Paramètre', 'Valeur']] + market_params, 
                           colWidths=[3*inch, 3*inch])
        market_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498DB')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#EAEDED'))
        ]))
        story.append(market_table)
        story.append(Spacer(1, 15))
    
    if financial_params:
        story.append(Paragraph("<b>Paramètres Financiers</b>", builder.subsection_style))
        financial_table = Table([['Paramètre', 'Valeur']] + financial_params, 
                              colWidths=[3*inch, 3*inch])
        financial_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#27AE60')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#EAEDED'))
        ]))
        story.append(financial_table)
        story.append(Spacer(1, 15))
    
    story.append(PageBreak())
    
    # === INDICATEURS DE RISQUE DÉTAILLÉS ===
    story.append(Paragraph("INDICATEURS DE RISQUE DÉTAILLÉS", builder.section_style))
    
    # Tableau des indicateurs avec évaluation
    risk_indicators_data = [['INDICATEUR', 'VALEUR', 'SEUIL', 'ÉVALUATION', 'IMPACT']]
    
    indicator_config = {
        'V': ('Valeur des Actifs', '{:,.0f} $', 'N/A', 'Fondamentale', 'Capacité de remboursement'),
        'sigma_A': ('Volatilité Actifs', '{:.2%}', '< 30%', 'Risque de marché', 'Stabilité des actifs'),
        'DD': ('Distance to Default', '{:.3f}', '> 2.0', 'Solvabilité', 'Marge de sécurité'),
        'PD': ('Probabilité Défaut', '{:.4%}', '< 5%', 'Risque crédit', 'Probabilité défaut'),
        'spread': ('Spread Crédit', '{:.3%}', '< 2%', 'Coût risque', 'Prime de risque')
    }
    
    for key, (label, format_str, threshold, category, impact) in indicator_config.items():
        if key in indicators:
            value = indicators[key]
            formatted_value = format_str.format(value)
            
            # Évaluation automatique
            if key == 'DD':
                status = '✓ Bon' if value > 3.0 else '⚠ Moyen' if value > 2.0 else '✗ Faible'
            elif key == 'PD':
                status = '✓ Faible' if value < 0.01 else '⚠ Modéré' if value < 0.05 else '✗ Élevé'
            elif key == 'spread':
                status = '✓ Bas' if value < 0.015 else '⚠ Moyen' if value < 0.03 else '✗ Élevé'
            elif key == 'sigma_A':
                status = '✓ Stable' if value < 0.3 else '⚠ Volatile' if value < 0.5 else '✗ Très volatile'
            else:
                status = '✓ Correct'
            
            risk_indicators_data.append([label, formatted_value, threshold, status, impact])
    
    risk_table = Table(risk_indicators_data, colWidths=[1.3*inch, 1*inch, 0.8*inch, 0.9*inch, 1.5*inch])
    risk_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2C3E50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#EAEDED')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8F9F9'), colors.white]),
        ('FONTSIZE', (0, 1), (-1, -1), 7)
    ]))
    story.append(risk_table)
    story.append(Spacer(1, 20))
    
    # === ANALYSE ET INTERPRÉTATION ===
    story.append(Paragraph("ANALYSE DÉTAILLÉE", builder.section_style))
    
    for i, interpretation in enumerate(interpretations, 1):
        clean_text = interpretation.replace('**', '').replace('`', '')
        analysis_text = f"""
        <b>Analyse {i}:</b> {clean_text}
        """
        story.append(Paragraph(analysis_text, builder.normal_style))
        story.append(Spacer(1, 10))
    
    story.append(PageBreak())
    
    # === RECOMMANDATIONS STRATÉGIQUES ===
    story.append(Paragraph("RECOMMANDATIONS STRATÉGIQUES", builder.section_style))
    
    # Tableau des recommandations priorisées
    recommendations_data = [['PRIORITÉ', 'CATÉGORIE', 'RECOMMANDATION', 'HORIZON']]
    
    for i, recommendation in enumerate(recs, 1):
        clean_rec = recommendation.replace('**', '').replace('`', '')
        
        # Classification intelligente des recommandations
        if any(keyword in clean_rec.lower() for keyword in ['urgence', 'immédiat', 'critique', 'défaut']):
            priority = "Élevée"
            category = "CRITIQUE"
            deadline = "Immédiat"
            color = colors.HexColor('#E74C3C')
        elif any(keyword in clean_rec.lower() for keyword in ['surveillance', 'renforcée', 'attention', 'vigilance']):
            priority = "Moyenne" 
            category = "SURVEILLANCE"
            deadline = "Court terme"
            color = colors.HexColor('#E67E22')
        elif any(keyword in clean_rec.lower() for keyword in ['recommande', 'envisager', 'optimisation']):
            priority = "Modérée"
            category = "OPTIMISATION"
            deadline = "Moyen terme"
            color = colors.HexColor('#F39C12')
        else:
            priority = "Basse"
            category = "STANDARD"
            deadline = "Long terme"
            color = colors.HexColor('#27AE60')
        
        recommendations_data.append([priority, category, clean_rec, deadline])
    
    rec_table = Table(recommendations_data, colWidths=[0.8*inch, 1*inch, 3.2*inch, 0.8*inch])
    rec_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495E')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('ALIGN', (2, 1), (2, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#EAEDED')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('FONTSIZE', (2, 1), (2, -1), 7),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8F9F9'), colors.white])
    ]))
    story.append(rec_table)
    story.append(Spacer(1, 20))
    
    # === PIED DE PAGE PROFESSIONNEL ===
    footer_content = f"""
    <para align="center">
        <font size="9" color="#2C3E50">
        <b>MertonRisk Analytics</b> - Plateforme d'Analyse Quantitative du Risque de Crédit<br/>
        </font>
        <font size="7" color="#7F8C8D">
        Développé par BAK Mohamed - Élève-Ingénieur ENSA Agadir<br/>
        Spécialité Finance & Ingénierie Décisionnelle<br/>
        Email: ahmedamb2001@gmail.com | Téléphone: +212 660 049 310<br/>
        LinkedIn: linkedin.com/in/mohamed-bak-006893245<br/>
        <i>Rapport généré le {dt} - Tous droits réservés</i>
        </font>
    </para>
    """
    
    story.append(Spacer(1, 20))
    story.append(Paragraph(footer_content, builder.note_style))
    
    # Génération du PDF
    doc.build(story)
    
    # Récupération du contenu PDF
    pdf_content = buffer.getvalue()
    buffer.close()
    
    return pdf_content

def build_report_md(ticker_or_name: str, params: dict, indicators: dict, interpretations: list, recs: list):
    """
    Version Markdown enrichie avec plus de détails
    """
    dt = datetime.utcnow().strftime("%d/%m/%Y à %H:%M UTC")
    md = []
    
    # En-tête professionnel
    md.append(f"# Rapport d'Analyse MertonRisk — {ticker_or_name}")
    md.append(f"*Généré le {dt}*")
    md.append("---")
    
    # Informations de contact
    md.append("### Réalisé par")
    md.append("- **Nom:** BAK Mohamed")
    md.append("- **Formation:** Élève-Ingénieur ENSA Agadir - Finance & Ingénierie Décisionnelle")
    md.append("- **Contact:** ahmedamb2001@gmail.com | +212 660 049 310")
    md.append("- **LinkedIn:** https://www.linkedin.com/in/mohamed-bak-006893245")
    md.append("")
    
    # Résumé exécutif détaillé
    md.append("## Résumé Exécutif")
    
    dd = indicators.get('DD', 0)
    pd_val = indicators.get('PD', 0)
    spread = indicators.get('spread', 0)
    V = indicators.get('V', 0)
    sigma_A = indicators.get('sigma_A', 0)
    
    # Calcul du risque détaillé
    if dd > 3.5 and pd_val < 0.005:
        risk_level = "TRÈS FAIBLE"
        risk_score = "Excellent"
    elif dd > 2.5 and pd_val < 0.02:
        risk_level = "FAIBLE" 
        risk_score = "Bon"
    elif dd > 1.5 and pd_val < 0.05:
        risk_level = "MODÉRÉ"
        risk_score = "Acceptable"
    elif dd > 0.5 and pd_val < 0.10:
        risk_level = "ÉLEVÉ"
        risk_score = "Préoccupant"
    else:
        risk_level = "TRÈS ÉLEVÉ"
        risk_score = "Critique"
    
    md.append(f"- **Niveau de risque global:** {risk_level} ({risk_score})")
    md.append(f"- **Distance to Default:** {dd:.3f} {'✓' if dd > 2 else '⚠' if dd > 1 else '✗'}")
    md.append(f"- **Probabilité de défaut:** {pd_val:.3%} {'✓' if pd_val < 0.01 else '⚠' if pd_val < 0.05 else '✗'}")
    md.append(f"- **Spread de crédit:** {spread:.3%} {'✓' if spread < 0.02 else '⚠' if spread < 0.05 else '✗'}")
    md.append(f"- **Valeur des actifs:** {V:,.0f} $")
    md.append(f"- **Volatilité des actifs:** {sigma_A:.2%}")
    md.append("")
    
    # Paramètres détaillés
    md.append("## Paramètres et Hypothèses")
    md.append("### Paramètres de Marché")
    for k, v in params.items():
        if k in ['ticker', 'source', 'method']:
            md.append(f"- **{k}:** {v}")
    
    md.append("### Paramètres Financiers")
    for k, v in params.items():
        if k not in ['ticker', 'source', 'method']:
            if isinstance(v, float):
                if k in ['r', 'sigma_E', 'sigma_A', 'PD', 'spread']:
                    md.append(f"- **{k}:** {v:.3%}")
                elif k in ['V', 'D', 'E_obs']:
                    md.append(f"- **{k}:** {v:,.0f} $")
                else:
                    md.append(f"- **{k}:** {v:.3f}")
            else:
                md.append(f"- **{k}:** {v}")
    md.append("")
    
    # Indicateurs techniques
    md.append("## Indicateurs Techniques Détaillés")
    
    indicator_details = {
        'V': ('Valeur des Actifs', '{:,.0f} $'),
        'sigma_A': ('Volatilité des Actifs', '{:.3%}'),
        'DD': ('Distance to Default', '{:.3f}'),
        'PD': ('Probabilité de Défaut', '{:.4%}'),
        'spread': ('Spread de Crédit', '{:.3%}')
    }
    
    for key, (label, format_str) in indicator_details.items():
        if key in indicators:
            value = indicators[key]
            md.append(f"- **{label}:** {format_str.format(value)}")
    md.append("")
    
    # Analyse détaillée
    md.append("## Analyse Détaillée")
    for i, n in enumerate(interpretations, 1):
        md.append(f"{i}. {n}")
    md.append("")
    
    # Recommandations priorisées
    md.append("## Recommandations Stratégiques")
    for i, r in enumerate(recs, 1):
        # Ajout d'indicateurs de priorité
        if any(keyword in r.lower() for keyword in ['urgence', 'immédiat', 'critique']):
            priority = "[HAUTE]"
        elif any(keyword in r.lower() for keyword in ['renforcée', 'surveillance renforcée']):
            priority = "[MOYENNE]"
        elif any(keyword in r.lower() for keyword in ['recommande', 'envisager']):
            priority = "[MODÉRÉE]"
        else:
            priority = "[BASSE]"
        
        md.append(f"{priority} **{i}.** {r}")
    md.append("")
    
    # Pied de page professionnel
    md.append("---")
    md.append("### Contact Professionnel")
    md.append("**BAK Mohamed**  ")
    md.append("Élève-Ingénieur en Finance Quantitative  ")
    md.append("ENSA Agadir - Finance & Ingénierie Décisionnelle  ")
    md.append("Email: ahmedamb2001@gmail.com  ")
    md.append("Téléphone: +212 660 049 310  ")
    md.append("LinkedIn: https://www.linkedin.com/in/mohamed-bak-006893245  ")
    md.append("")
    md.append("*Rapport généré par MertonRisk - Plateforme d'analyse quantitative du risque de crédit*")
    
    return "\n".join(md)




def build_report_md(ticker_or_name: str, params: dict, indicators: dict, interpretations: list, recs: list):
    """
    Génère un rapport Markdown professionnel avec mise en forme avancée
    """
    dt = datetime.utcnow().strftime("%d/%m/%Y à %H:%M UTC")
    md = []
    
    # === EN-TÊTE PROFESSIONNELLE ===
    md.append(f"# 📊 Rapport d'Analyse Financière - {ticker_or_name.upper()}")
    md.append(f"**Modèle Structurel de Merton**  ")
    md.append(f"*Généré le {dt}*  ")
    md.append("---")
    
    # === INFORMATIONS DE CONTACT ===
    md.append("## 👨‍💻 Analyste")
    md.append("- **Nom :** BAK Mohamed")
    md.append("- **Formation :** Élève-Ingénieur ENSA Agadir")
    md.append("- **Spécialité :** Finance & Ingénierie Décisionnelle")
    md.append("- **Email :** ahmedamb2001@gmail.com")
    md.append("- **Téléphone :** +212 660 049 310")
    md.append("- **LinkedIn :** https://www.linkedin.com/in/mohamed-bak-006893245")
    md.append("")
    
    # === RÉSUMÉ EXÉCUTIF ===
    md.append("## 🎯 Résumé Exécutif")
    
    # Calcul du niveau de risque
    dd = indicators.get('DD', 0)
    pd_val = indicators.get('PD', 0)
    spread = indicators.get('spread', 0)
    
    if dd > 3.0 and pd_val < 0.01:
        risk_level = "🟢 FAIBLE"
        risk_icon = "✅"
    elif dd > 2.0 and pd_val < 0.05:
        risk_level = "🟡 MODÉRÉ"
        risk_icon = "⚠️"
    elif dd > 1.0 and pd_val < 0.10:
        risk_level = "🟠 ÉLEVÉ"
        risk_icon = "⚠️"
    else:
        risk_level = "🔴 CRITIQUE"
        risk_icon = "❌"
    
    md.append(f"- **Niveau de risque :** {risk_level} {risk_icon}")
    md.append(f"- **Distance to Default :** `{dd:.3f}`")
    md.append(f"- **Probabilité de défaut :** `{pd_val:.3%}`")
    md.append(f"- **Spread de crédit :** `{spread:.3%}`")
    md.append(f"- **Valeur des actifs :** `{indicators.get('V', 0):,.0f} $`")
    md.append("")
    
    # === PARAMÈTRES DÉTAILLÉS ===
    md.append("## ⚙️ Paramètres d'Analyse")
    
    # Paramètres de marché
    md.append("### 📈 Paramètres de Marché")
    market_params = ['ticker', 'source', 'method', 'T']
    for k in market_params:
        if k in params:
            v = params[k]
            md.append(f"- **{k} :** `{v}`")
    
    # Paramètres financiers
    md.append("### 💰 Paramètres Financiers")
    financial_keys = ['D', 'E_obs', 'sigma_E', 'r']
    for k in financial_keys:
        if k in params:
            v = params[k]
            if isinstance(v, float):
                if k in ['r', 'sigma_E']:
                    md.append(f"- **{k} :** `{v:.3%}`")
                elif k in ['D', 'E_obs']:
                    md.append(f"- **{k} :** `{v:,.0f} $`")
                else:
                    md.append(f"- **{k} :** `{v:.4f}`")
            else:
                md.append(f"- **{k} :** `{v}`")
    md.append("")
    
    # === INDICATEURS DE RISQUE ===
    md.append("## 📊 Indicateurs de Risque Détaillés")
    
    indicator_config = {
        'V': ('Valeur des Actifs', '{:,.0f} $'),
        'sigma_A': ('Volatilité des Actifs', '{:.3%}'),
        'DD': ('Distance to Default', '{:.3f}'),
        'PD': ('Probabilité de Défaut', '{:.4%}'),
        'spread': ('Spread de Crédit', '{:.3%}')
    }
    
    for key, (label, format_str) in indicator_config.items():
        if key in indicators:
            value = indicators[key]
            formatted_value = format_str.format(value)
            
            # Ajout d'indicateurs visuels
            if key == 'DD':
                status = "✅" if value > 2.0 else "⚠️" if value > 1.0 else "❌"
            elif key == 'PD':
                status = "✅" if value < 0.02 else "⚠️" if value < 0.05 else "❌"
            elif key == 'spread':
                status = "✅" if value < 0.02 else "⚠️" if value < 0.05 else "❌"
            elif key == 'sigma_A':
                status = "✅" if value < 0.3 else "⚠️" if value < 0.5 else "❌"
            else:
                status = "📊"
            
            md.append(f"- **{label} :** `{formatted_value}` {status}")
    md.append("")
    
    # === INTERPRÉTATIONS DÉTAILLÉES ===
    md.append("## 🔍 Analyse et Interprétation")
    
    for i, interpretation in enumerate(interpretations, 1):
        clean_text = interpretation.replace('**', '').replace('`', '')
        md.append(f"{i}. **Analyse :** {clean_text}")
    md.append("")
    
    # === RECOMMANDATIONS STRATÉGIQUES ===
    md.append("## 💡 Recommandations Stratégiques")
    
    for i, recommendation in enumerate(recs, 1):
        clean_rec = recommendation.replace('**', '').replace('`', '')
        
        # Classification des priorités
        if any(keyword in clean_rec.lower() for keyword in ['urgence', 'immédiat', 'critique', 'défaut']):
            priority = "🔴 HAUTE PRIORITÉ"
        elif any(keyword in clean_rec.lower() for keyword in ['surveillance', 'renforcée', 'attention']):
            priority = "🟠 PRIORITÉ MOYENNE"
        elif any(keyword in clean_rec.lower() for keyword in ['recommande', 'envisager', 'optimisation']):
            priority = "🟡 PRIORITÉ STANDARD"
        else:
            priority = "🟢 RECOMMANDATION GÉNÉRALE"
        
        md.append(f"### {priority}")
        md.append(f"{i}. {clean_rec}")
        md.append("")
    
    # === MÉTHODOLOGIE ===
    md.append("## 🔬 Méthodologie")
    md.append("""
Ce rapport utilise le **Modèle Structurel de Merton (1974)** pour l'évaluation du risque de crédit :

- **Approche :** Modélisation de la valeur des actifs comme un processus stochastique
- **Méthode :** Estimation par maximum de vraisemblance (algorithme Newton-Raphson)
- **Données :** Utilisation des données de marché en temps réel
- **Avantage :** Mesure forward-looking du risque de crédit

**Équations clés :**
- Distance to Default : `DD = [ln(V/D) + (r + σ_A²/2)T] / (σ_A√T)`
- Probabilité de Défaut : `PD = N(-DD)`
- Spread de crédit : `spread = -ln(1 - PD)/T - r`
""")
    
    # === PIED DE PAGE ===
    md.append("---")
    md.append("## 📞 Contact Professionnel")
    md.append("""
**BAK Mohamed**  
Élève-Ingénieur en Finance Quantitative  
ENSA Agadir - Finance & Ingénierie Décisionnelle  
📧 ahmedamb2001@gmail.com  
📱 +212 660 049 310  
🔗 https://www.linkedin.com/in/mohamed-bak-006893245  

*Rapport généré par MertonRisk - Plateforme d'analyse quantitative du risque de crédit*  
*Document confidentiel - Usage exclusif du destinataire*
""")
    
    return "\n".join(md)