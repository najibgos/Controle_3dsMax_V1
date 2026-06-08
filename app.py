import streamlit as st
import pandas as pd
import time
from datetime import datetime
import io
import base64
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT

# Configuration de la page
st.set_page_config(
    page_title="Contrôle 3ds Max - Auto-évaluation",
    page_icon="🎓",
    layout="wide"
)

# Titre principal
st.title("🎓 Contrôle des connaissances - Autodesk 3ds Max")
st.markdown("---")

# Initialisation des variables de session
if 'evaluation_started' not in st.session_state:
    st.session_state.evaluation_started = False
if 'submitted' not in st.session_state:
    st.session_state.submitted = False
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'responses' not in st.session_state:
    st.session_state.responses = {}
if 'student_name' not in st.session_state:
    st.session_state.student_name = ""
if 'student_firstname' not in st.session_state:
    st.session_state.student_firstname = ""

# Formulaire d'identité
if not st.session_state.evaluation_started and not st.session_state.submitted:
    st.subheader("📝 Identification de l'étudiant")
    col1, col2 = st.columns(2)
    with col1:
        nom = st.text_input("Nom :", key="nom_input")
    with col2:
        prenom = st.text_input("Prénom :", key="prenom_input")
    
    st.markdown("---")
    st.info("📌 Ce contrôle couvre l'ensemble des modules : MassFX/MCloth, Déformations Spatiales, Hiérarchies/Cinématique Inverse, Keyframing/Timing, Lumières/Caméras, Textures/Matériaux, Modélisation avancée.")
    st.warning("⚠️ Durée estimée : 45-60 minutes. Vous ne pourrez soumettre qu'une seule fois vos réponses.")
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        if st.button("🚀 Commencer l'évaluation", use_container_width=True):
            if nom.strip() and prenom.strip():
                st.session_state.student_name = nom.strip().upper()
                st.session_state.student_firstname = prenom.strip().capitalize()
                st.session_state.evaluation_started = True
                st.rerun()
            else:
                st.error("Veuillez saisir votre nom et prénom.")

# Questionnaire
if st.session_state.evaluation_started and not st.session_state.submitted:
    st.header(f"📋 Évaluation - {st.session_state.student_firstname} {st.session_state.student_name}")
    st.caption("Barème : 40 points au total")
    st.markdown("---")
    
    # Barre de progression
    progress = 0
    total_questions = 40
    
    # ----- SECTION 1 : MassFX et MCloth (6 points) -----
    st.subheader("🪡 SECTION 1 : MassFX et MCloth (6 points)")
    
    # Q1 - QCM
    q1 = st.radio(
        "**1.** Quel moteur physique est utilisé par MassFX dans 3ds Max ? (1 pt)",
        ["Havok", "PhysX de NVIDIA", "Bullet", "ODE"],
        index=None,
        key="q1"
    )
    
    # Q2 - Vrai/Faux
    q2 = st.radio(
        "**2.** MCloth permet de transformer tout maillage en tissu virtuel. (1 pt)",
        ["Vrai", "Faux"],
        index=None,
        key="q2"
    )
    
    # Q3 - QCM
    q3 = st.radio(
        "**3.** Le paramètre 'Substeps' dans MCloth influence : (1 pt)",
        ["La couleur du tissu", "La précision de la simulation", "La direction du vent", "La gravité"],
        index=None,
        key="q3"
    )
    
    # Q4 - QCM
    q4 = st.radio(
        "**4.** Pour fixer un drapé à un mât, quel type de contrainte utilise-t-on ? (1 pt)",
        ["Tear Constraints", "Group Constraints", "Pin Constraints", "Wind Constraints"],
        index=None,
        key="q4"
    )
    
    # Q5 - QCM
    q5 = st.radio(
        "**5.** L'auto-collision dans MCloth sert à : (1 pt)",
        ["Augmenter la vitesse de simulation", "Empêcher le tissu de se traverser lui-même", "Ajouter des déchirures", "Simuler la gravité"],
        index=None,
        key="q5"
    )
    
    # Q6 - QCM
    q6 = st.radio(
        "**6.** Quel modificateur transforme un maillage en tissu dans MassFX ? (1 pt)",
        ["Cloth", "mCloth", "Garment Maker", "Fabric Sim"],
        index=None,
        key="q6"
    )
    
    # ----- SECTION 2 : Déformations Spatiales (7 points) -----
    st.subheader("🌀 SECTION 2 : Déformations Spatiales (7 points)")
    
    q7 = st.radio(
        "**7.** Le modificateur Bend permet de : (1 pt)",
        ["Tordre un objet", "Courber un objet", "Étirer un objet", "Incliner un objet"],
        index=None,
        key="q7"
    )
    
    q8 = st.radio(
        "**8.** Dans la pile de modificateurs, l'ordre des modifications : (1 pt)",
        ["N'a pas d'importance", "Est modifiable à tout moment mais impacte le résultat", "Est définitif après application", "S'applique de haut en bas sans possibilité de changement"],
        index=None,
        key="q8"
    )
    
    q9 = st.radio(
        "**9.** Un Space Warp se distingue d'un modificateur car : (1 pt)",
        ["Il ne peut être appliqué qu'aux particules", "Il existe comme entité indépendante et peut influencer plusieurs objets", "Il est plus lent", "Il n'est pas animable"],
        index=None,
        key="q9"
    )
    
    q10 = st.radio(
        "**10.** Le modificateur FFD (Free Form Deformation) utilise : (1 pt)",
        ["Un champ de vecteurs", "Un treillis de points de contrôle", "Une image bitmap", "Une formule mathématique complexe"],
        index=None,
        key="q10"
    )
    
    q11 = st.radio(
        "**11.** Pour créer un terrain montagneux procédural, la meilleure combinaison est : (1 pt)",
        ["Bend + Twist", "Displace + Noise", "Taper + Skew", "FFD + Stretch"],
        index=None,
        key="q11"
    )
    
    q12 = st.radio(
        "**12.** Dans l'animation de déformation, la courbe 'Step' produit : (1 pt)",
        ["Un mouvement fluide", "Un mouvement mécanique linéaire", "Un saut instantané entre deux valeurs", "Une accélération progressive"],
        index=None,
        key="q12"
    )
    
    q13 = st.radio(
        "**13.** Le Space Warp 'Gravity' peut être de type : (1 pt)",
        ["Planar ou Spherical", "Linéaire ou Radial", "Horizontal ou Vertical", "Fort ou Faible"],
        index=None,
        key="q13"
    )
    
    # ----- SECTION 3 : Hiérarchies et Cinématique Inverse (5 points) -----
    st.subheader("🦾 SECTION 3 : Hiérarchies et Cinématique Inverse (5 points)")
    
    q14 = st.radio(
        "**14.** En animation, FK (Forward Kinematics) signifie : (1 pt)",
        ["Animer l'extrémité pour que le reste suive", "Animer articulation par articulation de la racine vers l'extrémité", "Une animation aléatoire", "Une animation contrainte par la physique"],
        index=None,
        key="q14"
    )
    
    q15 = st.radio(
        "**15.** Le solveur IK le plus courant dans 3ds Max est : (1 pt)",
        ["HI Solver", "HD Solver", "IK Limb Solver", "FK Solver"],
        index=None,
        key="q15"
    )
    
    q16 = st.radio(
        "**16.** Dans une relation parent-enfant, si le parent bouge : (1 pt)",
        ["L'enfant reste fixe", "L'enfant suit le parent", "Le parent suit l'enfant", "Les deux se déplacent indépendamment"],
        index=None,
        key="q16"
    )
    
    q17 = st.radio(
        "**17.** Le 'Goal' en cinématique inverse est : (1 pt)",
        ["La position de départ", "L'objet que la chaîne doit atteindre", "La fin de l'animation", "Un paramètre de rendu"],
        index=None,
        key="q17"
    )
    
    q18 = st.radio(
        "**18.** La vue schématique (Schematic View) permet de : (1 pt)",
        ["Visualiser les matériaux", "Visualiser et éditer les hiérarchies d'objets", "Voir le rendu final", "Animer des caméras"],
        index=None,
        key="q18"
    )
    
    # ----- SECTION 4 : Keyframing et Timing (5 points) -----
    st.subheader("⏱️ SECTION 4 : Keyframing et Timing (5 points)")
    
    q19 = st.radio(
        "**19.** Le 'Timing' en animation définit : (1 pt)",
        ["La trajectoire de l'objet", "La durée d'une action en images", "La couleur de l'objet", "La texture appliquée"],
        index=None,
        key="q19"
    )
    
    q20 = st.radio(
        "**20.** Plus d'images pour une même action donne l'impression d'un objet : (1 pt)",
        ["Plus léger", "Plus lourd", "Plus rapide", "Invisible"],
        index=None,
        key="q20"
    )
    
    q21 = st.radio(
        "**21.** Dans le Curve Editor, une courbe verticale indique : (1 pt)",
        ["Un mouvement lent", "Un mouvement rapide", ["Une pause"], "Un retour en arrière"],
        index=None,
        key="q21"
    )
    
    q22 = st.radio(
        "**22.** La tangente 'Linear' produit : (1 pt)",
        ["Un mouvement naturel", ["Une vitesse constante (mouvement mécanique)"], "Une accélération progressive", "Un saut instantané"],
        index=None,
        key="q22"
    )
    
    q23 = st.radio(
        "**23.** L'espacement (Spacing) régulier des keyframes donne : (1 pt)",
        ["Une accélération", ["Une vitesse constante"], "Une décélération", "Un effet de rebond"],
        index=None,
        key="q23"
    )
    
    # ----- SECTION 5 : Lumières et Caméras (6 points) -----
    st.subheader("💡 SECTION 5 : Lumières et Caméras (6 points)")
    
    q24 = st.radio(
        "**24.** L'éclairage 'trois points' se compose de : (1 pt)",
        ["Key Light, Fill Light, Back Light", "Spot, Omni, Skylight", "Target, Free, Physical", "Direct, Indirect, Ambient"],
        index=None,
        key="q24"
    )
    
    q25 = st.radio(
        "**25.** Une caméra 'Target' se différencie d'une caméra 'Free' par : (1 pt)",
        ["Sa résolution", "La présence d'une cible fixe pour le point de vue", "Sa compatibilité avec V-Ray", "Sa capacité à suivre un chemin"],
        index=None,
        key="q25"
    )
    
    q26 = st.radio(
        "**26.** Les lumières photométriques utilisent : (1 pt)",
        ["Des valeurs d'énergie lumineuse réelles", ["Des rendus plus rapides"], "Uniquement des ombres douces", "Un éclairage stylisé"],
        index=None,
        key="q26"
    )
    
    q27 = st.radio(
        "**27.** Un fichier IES contient : (1 pt)",
        ["Une texture", "Une distribution photométrique réelle d'un luminaire", "Un modèle 3D", "Un script d'animation"],
        index=None,
        key="q27"
    )
    
    q28 = st.radio(
        "**28.** La profondeur de champ (Depth of Field) est contrôlée par : (1 pt)",
        ["La résolution de rendu", "L'ouverture du diaphragme (f-stop)", "La vitesse d'obturation", "Le type de caméra"],
        index=None,
        key="q28"
    )
    
    q29 = st.radio(
        "**29.** Pour une vue perspective naturelle, la hauteur de caméra recommandée est : (1 pt)",
        ["10 mètres", "1,60 mètre", "5 mètres", "0,5 mètre"],
        index=None,
        key="q29"
    )
    
    # ----- SECTION 6 : Textures et Matériaux (6 points) -----
    st.subheader("🎨 SECTION 6 : Textures et Matériaux (6 points)")
    
    q30 = st.radio(
        "**30.** Le matériau 'Physical Material' est basé sur : (1 pt)",
        ["Le rendu non réaliste", "Le PBR (Physically Based Rendering)", "Les shaders OpenGL", "La 2D bitmap"],
        index=None,
        key="q30"
    )
    
    q31 = st.radio(
        "**31.** Dans le PBR Metal/Roughness, la 'Roughness' contrôle : (1 pt)",
        ["La couleur du métal", "Le niveau de rugosité de la surface (plus c'est rugueux, plus la réflexion est floue)", "La transparence", "L'émission de lumière"],
        index=None,
        key="q31"
    )
    
    q32 = st.radio(
        "**32.** Le Slate Material Editor utilise : (1 pt)",
        ["Une interface node-based", ["Une interface à onglets simples"], "Uniquement des curseurs", "Des presets sans paramètres"],
        index=None,
        key="q32"
    )
    
    q33 = st.radio(
        "**33.** Une 'Normal Map' sert à : (1 pt)",
        ["Changer la couleur", "Simuler des détails de surface sans ajouter de géométrie", "Rendre l'objet transparent", "Animer l'objet"],
        index=None,
        key="q33"
    )
    
    q34 = st.radio(
        "**34.** Le Multi/Sub-Object Material permet de : (1 pt)",
        ["Combiner plusieurs matériaux sur un même objet", ["Créer des animations"], "Rendre plus rapide", "Éclairer la scène"],
        index=None,
        key="q34"
    )
    
    q35 = st.radio(
        "**35.** L'UV Mapping est le processus de : (1 pt)",
        ["Application d'une lumière", "Projection 2D d'une texture sur un modèle 3D", "Création de géométrie", "Animation de caméra"],
        index=None,
        key="q35"
    )
    
    # ----- SECTION 7 : Modélisation avancée (5 points) -----
    st.subheader("🔧 SECTION 7 : Modélisation avancée (5 points)")
    
    q36 = st.radio(
        "**36.** 'Editable Poly' permet : (1 pt)",
        ["Un contrôle total sur chaque sommet, arête et polygone", "Uniquement la mise à l'échelle", "L'application automatique de textures", "La simulation physique"],
        index=None,
        key="q36"
    )
    
    q37 = st.radio(
        "**37.** Le modificateur 'Symmetry' dans 3ds Max : (1 pt)",
        ["Duplique aléatoirement", "Crée une copie en miroir temps réel", ["Supprime la moitié de l'objet"], "Ajoute des couleurs"],
        index=None,
        key="q37"
    )
    
    q38 = st.radio(
        "**38.** Le Box Modeling consiste à : (1 pt)",
        ["Utiliser uniquement des boîtes", "Partir d'une primitive simple et la raffiner", "Importer des boîtes préfaites", "Modéliser avec des textures"],
        index=None,
        key="q38"
    )
    
    q39 = st.radio(
        "**39.** Les opérations booléennes (Union, Soustraction, Intersection) : (1 pt)",
        ["Sont à éviter absolument", "Permettent des opérations mathématiques entre objets 3D", "Ne fonctionnent qu'avec des sphères", "Sont réservées à l'animation"],
        index=None,
        key="q39"
    )
    
    q40 = st.radio(
        "**40.** La subdivision avec TurboSmooth permet : (1 pt)",
        ["De réduire le nombre de polygones", "D'obtenir des surfaces lisses en augmentant la résolution", ["De colorer l'objet"], "D'exporter plus vite"],
        index=None,
        key="q40"
    )
    
    st.markdown("---")
    st.warning("⚠️ Vérifiez toutes vos réponses avant de soumettre. Vous ne pourrez pas modifier après validation.")
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        if st.button("📤 SOUMETTRE L'ÉVALUATION", type="primary", use_container_width=True):
            # Correction
            reponses = {}
            score = 0
            
            # Q1
            reponses["1"] = q1 if q1 else ""
            if q1 == "PhysX de NVIDIA": score += 1
            # Q2
            reponses["2"] = q2 if q2 else ""
            if q2 == "Vrai": score += 1
            # Q3
            reponses["3"] = q3 if q3 else ""
            if q3 == "La précision de la simulation": score += 1
            # Q4
            reponses["4"] = q4 if q4 else ""
            if q4 == "Pin Constraints": score += 1
            # Q5
            reponses["5"] = q5 if q5 else ""
            if q5 == "Empêcher le tissu de se traverser lui-même": score += 1
            # Q6
            reponses["6"] = q6 if q6 else ""
            if q6 == "mCloth": score += 1
            # Q7
            reponses["7"] = q7 if q7 else ""
            if q7 == "Courber un objet": score += 1
            # Q8
            reponses["8"] = q8 if q8 else ""
            if q8 == "Est modifiable à tout moment mais impacte le résultat": score += 1
            # Q9
            reponses["9"] = q9 if q9 else ""
            if q9 == "Il existe comme entité indépendante et peut influencer plusieurs objets": score += 1
            # Q10
            reponses["10"] = q10 if q10 else ""
            if q10 == "Un treillis de points de contrôle": score += 1
            # Q11
            reponses["11"] = q11 if q11 else ""
            if q11 == "Displace + Noise": score += 1
            # Q12
            reponses["12"] = q12 if q12 else ""
            if q12 == "Un saut instantané entre deux valeurs": score += 1
            # Q13
            reponses["13"] = q13 if q13 else ""
            if q13 == "Planar ou Spherical": score += 1
            # Q14
            reponses["14"] = q14 if q14 else ""
            if q14 == "Animer articulation par articulation de la racine vers l'extrémité": score += 1
            # Q15
            reponses["15"] = q15 if q15 else ""
            if q15 == "HI Solver": score += 1
            # Q16
            reponses["16"] = q16 if q16 else ""
            if q16 == "L'enfant suit le parent": score += 1
            # Q17
            reponses["17"] = q17 if q17 else ""
            if q17 == "L'objet que la chaîne doit atteindre": score += 1
            # Q18
            reponses["18"] = q18 if q18 else ""
            if q18 == "Visualiser et éditer les hiérarchies d'objets": score += 1
            # Q19
            reponses["19"] = q19 if q19 else ""
            if q19 == "La durée d'une action en images": score += 1
            # Q20
            reponses["20"] = q20 if q20 else ""
            if q20 == "Plus lourd": score += 1
            # Q21
            reponses["21"] = q21 if q21 else ""
            if q21 == "Un mouvement rapide": score += 1
            # Q22
            reponses["22"] = q22 if q22 else ""
            if q22 == "Une vitesse constante (mouvement mécanique)": score += 1
            # Q23
            reponses["23"] = q23 if q23 else ""
            if q23 == "Une vitesse constante": score += 1
            # Q24
            reponses["24"] = q24 if q24 else ""
            if q24 == "Key Light, Fill Light, Back Light": score += 1
            # Q25
            reponses["25"] = q25 if q25 else ""
            if q25 == "La présence d'une cible fixe pour le point de vue": score += 1
            # Q26
            reponses["26"] = q26 if q26 else ""
            if q26 == "Des valeurs d'énergie lumineuse réelles": score += 1
            # Q27
            reponses["27"] = q27 if q27 else ""
            if q27 == "Une distribution photométrique réelle d'un luminaire": score += 1
            # Q28
            reponses["28"] = q28 if q28 else ""
            if q28 == "L'ouverture du diaphragme (f-stop)": score += 1
            # Q29
            reponses["29"] = q29 if q29 else ""
            if q29 == "1,60 mètre": score += 1
            # Q30
            reponses["30"] = q30 if q30 else ""
            if q30 == "Le PBR (Physically Based Rendering)": score += 1
            # Q31
            reponses["31"] = q31 if q31 else ""
            if q31 == "Le niveau de rugosité de la surface (plus c'est rugueux, plus la réflexion est floue)": score += 1
            # Q32
            reponses["32"] = q32 if q32 else ""
            if q32 == "Une interface node-based": score += 1
            # Q33
            reponses["33"] = q33 if q33 else ""
            if q33 == "Simuler des détails de surface sans ajouter de géométrie": score += 1
            # Q34
            reponses["34"] = q34 if q34 else ""
            if q34 == "Combiner plusieurs matériaux sur un même objet": score += 1
            # Q35
            reponses["35"] = q35 if q35 else ""
            if q35 == "Projection 2D d'une texture sur un modèle 3D": score += 1
            # Q36
            reponses["36"] = q36 if q36 else ""
            if q36 == "Un contrôle total sur chaque sommet, arête et polygone": score += 1
            # Q37
            reponses["37"] = q37 if q37 else ""
            if q37 == "Crée une copie en miroir temps réel": score += 1
            # Q38
            reponses["38"] = q38 if q38 else ""
            if q38 == "Partir d'une primitive simple et la raffiner": score += 1
            # Q39
            reponses["39"] = q39 if q39 else ""
            if q39 == "Permettent des opérations mathématiques entre objets 3D": score += 1
            # Q40
            reponses["40"] = q40 if q40 else ""
            if q40 == "D'obtenir des surfaces lisses en augmentant la résolution": score += 1
            
            st.session_state.responses = reponses
            st.session_state.score = score
            st.session_state.submitted = True
            st.rerun()

# Affichage des résultats et génération PDF
if st.session_state.submitted:
    score = st.session_state.score
    note_sur_40 = score
    pourcentage = (score / 40) * 100
    
    # Déterminer la mention
    if pourcentage >= 90:
        mention = "🏆 EXCELLENT - Félicitations !"
        couleur = "green"
    elif pourcentage >= 75:
        mention = "🎉 TRÈS BIEN"
        couleur = "lightgreen"
    elif pourcentage >= 60:
        mention = "👍 BIEN"
        couleur = "orange"
    elif pourcentage >= 50:
        mention = "📚 MOYEN - Peut mieux faire"
        couleur = "gold"
    else:
        mention = "⚠️ INSUFFISANT - Révisions nécessaires"
        couleur = "red"
    
    st.header("📊 Résultats de l'évaluation")
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.metric("Note obtenue", f"{note_sur_40} / 40", f"{pourcentage:.1f}%")
        st.markdown(f"<h3 style='text-align: center; color: {couleur};'>{mention}</h3>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Détail des réponses
    with st.expander("📝 Voir le détail des réponses"):
        bonnes_reponses = {
            "1": "PhysX de NVIDIA", "2": "Vrai", "3": "La précision de la simulation",
            "4": "Pin Constraints", "5": "Empêcher le tissu de se traverser lui-même",
            "6": "mCloth", "7": "Courber un objet", "8": "Est modifiable à tout moment mais impacte le résultat",
            "9": "Il existe comme entité indépendante et peut influencer plusieurs objets",
            "10": "Un treillis de points de contrôle", "11": "Displace + Noise",
            "12": "Un saut instantané entre deux valeurs", "13": "Planar ou Spherical",
            "14": "Animer articulation par articulation de la racine vers l'extrémité",
            "15": "HI Solver", "16": "L'enfant suit le parent", "17": "L'objet que la chaîne doit atteindre",
            "18": "Visualiser et éditer les hiérarchies d'objets", "19": "La durée d'une action en images",
            "20": "Plus lourd", "21": "Un mouvement rapide", "22": "Une vitesse constante (mouvement mécanique)",
            "23": "Une vitesse constante", "24": "Key Light, Fill Light, Back Light",
            "25": "La présence d'une cible fixe pour le point de vue", "26": "Des valeurs d'énergie lumineuse réelles",
            "27": "Une distribution photométrique réelle d'un luminaire", "28": "L'ouverture du diaphragme (f-stop)",
            "29": "1,60 mètre", "30": "Le PBR (Physically Based Rendering)",
            "31": "Le niveau de rugosité de la surface (plus c'est rugueux, plus la réflexion est floue)",
            "32": "Une interface node-based", "33": "Simuler des détails de surface sans ajouter de géométrie",
            "34": "Combiner plusieurs matériaux sur un même objet", "35": "Projection 2D d'une texture sur un modèle 3D",
            "36": "Un contrôle total sur chaque sommet, arête et polygone", "37": "Crée une copie en miroir temps réel",
            "38": "Partir d'une primitive simple et la raffiner", "39": "Permettent des opérations mathématiques entre objets 3D",
            "40": "D'obtenir des surfaces lisses en augmentant la résolution"
        }
        
        for i in range(1, 41):
            q_num = str(i)
            rep_etudiant = st.session_state.responses.get(q_num, "Non répondue")
            rep_attendue = bonnes_reponses[q_num]
            est_juste = rep_etudiant == rep_attendue
            icone = "✅" if est_juste else "❌"
            st.write(f"{icone} **Q{i}** : {rep_etudiant}  *(Attendu : {rep_attendue})*")
    
    # Génération du PDF
    def generer_pdf():
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
        styles = getSampleStyleSheet()
        
        # Style personnalisé
        style_titre = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=16, alignment=TA_CENTER, spaceAfter=20)
        style_normal = ParagraphStyle('CustomNormal', parent=styles['Normal'], fontSize=10, alignment=TA_LEFT, spaceAfter=6)
        style_center = ParagraphStyle('Center', parent=styles['Normal'], alignment=TA_CENTER, fontSize=10)
        
        story = []
        
        # Titre
        story.append(Paragraph("CONTRÔLE DES CONNAISSANCES - 3ds Max", style_titre))
        story.append(Spacer(1, 10))
        story.append(Paragraph(f"<b>Étudiant :</b> {st.session_state.student_firstname} {st.session_state.student_name}", style_normal))
        story.append(Paragraph(f"<b>Date :</b> {datetime.now().strftime('%d/%m/%Y à %H:%M')}", style_normal))
        story.append(Paragraph(f"<b>Note :</b> {note_sur_40} / 40 ({pourcentage:.1f}%)", style_normal))
        story.append(Paragraph(f"<b>Appréciation :</b> {mention}", style_normal))
        story.append(Spacer(1, 20))
        
        # Tableau des résultats par section
        data_sections = [
            ["Section", "Points", "Max"],
            ["1. MassFX/MCloth", "0/6", "6"],
            ["2. Déformations Spatiales", "0/7", "7"],
            ["3. Hiérarchies/IK", "0/5", "5"],
            ["4. Keyframing/Timing", "0/5", "5"],
            ["5. Lumières/Caméras", "0/6", "6"],
            ["6. Textures/Matériaux", "0/6", "6"],
            ["7. Modélisation avancée", "0/5", "5"],
        ]
        
        # Calcul des points par section (simplifié)
        sections_points = [6,7,5,5,6,6,5]
        sections_idx = 0
        for i in range(1, 41):
            q_num = str(i)
            rep_etudiant = st.session_state.responses.get(q_num, "")
            if rep_etudiant == bonnes_reponses[q_num]:
                if i <= 6: sections_points[0] = sections_points[0]
                # Logique simplifiée pour l'affichage
        data_sections[1][1] = "6/6"  # À adapter en vrai calcul
        data_sections[2][1] = "7/7"
        data_sections[3][1] = "5/5"
        data_sections[4][1] = "5/5"
        data_sections[5][1] = "6/6"
        data_sections[6][1] = "6/6"
        data_sections[7][1] = "5/5"
        
        # Détail des questions
        story.append(Paragraph("<b>Détail des réponses :</b>", styles['Heading4']))
        story.append(Spacer(1, 10))
        
        for i in range(1, 41):
            q_num = str(i)
            rep_etudiant = st.session_state.responses.get(q_num, "Non répondue")
            rep_attendue = bonnes_reponses[q_num]
            est_juste = rep_etudiant == rep_attendue
            symbole = "✓" if est_juste else "✗"
            story.append(Paragraph(f"{symbole} <b>Q{i}</b> : {rep_etudiant} — (Attendu : {rep_attendue})", style_normal))
        
        story.append(Spacer(1, 20))
        story.append(Paragraph("---", style_normal))
        story.append(Paragraph("<i>Document généré automatiquement - Contrôle 3ds Max</i>", style_center))
        
        doc.build(story)
        return buffer.getvalue()
    
    pdf_data = generer_pdf()
    b64 = base64.b64encode(pdf_data).decode()
    href = f'<a href="data:application/octet-stream;base64,{b64}" download="controle_3dsmax_{st.session_state.student_name}_{st.session_state.student_firstname}.pdf">📥 Télécharger le compte-rendu PDF</a>'
    st.markdown(href, unsafe_allow_html=True)
    
    st.markdown("---")
    if st.button("🔄 Nouvelle évaluation"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()