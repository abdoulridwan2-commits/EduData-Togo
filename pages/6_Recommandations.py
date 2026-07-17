import streamlit as st
from src.theme import load_theme

# =====================================================
# CONFIGURATION DE LA PAGE
# =====================================================

st.set_page_config(
    page_title="Recommandations",
    layout="wide"
)
load_theme()

# =====================================================
# STYLE CSS
# =====================================================

st.markdown("""
<style>

.stApp{
    background: linear-gradient(135deg, #F0F9FF, #E0F2FE, #EEF2FF);
}

/* Carte du titre */
.title-card{
    background: linear-gradient(to right, #2563EB, #7C3AED);
    padding: 35px;
    border-radius: 25px;
    color: white;
    text-align: center;
    box-shadow: 0px 8px 20px rgba(0,0,0,0.15);
}

/* Cartes des recommandations */
.reco-card{
    background: white;
    padding: 25px;
    border-radius: 25px;
    box-shadow: 0px 8px 20px rgba(0,0,0,0.1);
    margin-bottom: 25px;
}

/* Carte de conclusion */
.footer-card{
    background: linear-gradient(to right, #10B981, #06B6D4);
    padding: 30px;
    border-radius: 25px;
    color: white;
    box-shadow: 0px 8px 20px rgba(0,0,0,0.15);
}

/* Liste */
ul{
    font-size:18px;
}

li{
    margin-bottom:10px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# TITRE PRINCIPAL
# =====================================================

st.markdown("""
<div class="title-card">

<h1> EduData Togo</h1>

<h2>Recommandations Stratégiques</h2>

<p>
Vers une éducation plus équitable grâce à l'analyse des données.
</p>

</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")


# =====================================================
# RECOMMANDATION 1
# =====================================================

st.markdown("""
<div class="reco-card">

<h2>Renforcer les infrastructures scolaires</h2>

<ul>

<li>Améliorer l'accès aux toilettes scolaires.</li>

<li>Accélérer l'électrification des établissements.</li>

<li>Développer les bibliothèques scolaires.</li>

<li>Moderniser les infrastructures sportives des écoles.</li>

<li>Prioriser les investissements dans les zones les plus vulnérables.</li>

</ul>

</div>
""", unsafe_allow_html=True)


# =====================================================
# RECOMMANDATION 2
# =====================================================

st.markdown("""
<div class="reco-card">

<h2>Renforcer les ressources humaines</h2>

<ul>

<li>Poursuivre le recrutement des enseignants.</li>

<li>Améliorer la répartition territoriale des enseignants.</li>

<li>Investir dans la formation continue du personnel éducatif.</li>

<li>Renforcer les capacités pédagogiques des établissements.</li>

</ul>

</div>
""", unsafe_allow_html=True)


# =====================================================
# RECOMMANDATION 3
# =====================================================

st.markdown("""
<div class="reco-card">

<h2> Améliorer les performances scolaires</h2>

<ul>

<li>Suivre régulièrement les indicateurs éducatifs.</li>

<li>Réduire les disparités entre les territoires.</li>

<li>Mettre en œuvre des politiques publiques fondées sur les données.</li>

<li>Renforcer l'accès à une éducation inclusive et de qualité.</li>

</ul>

</div>
""", unsafe_allow_html=True)


# =====================================================
# RECOMMANDATION 4
# =====================================================

st.markdown("""
<div class="reco-card">

<h2>Valoriser les données ouvertes</h2>

<ul>

<li>Encourager l'utilisation des données ouvertes dans la prise de décision.</li>

<li>Mettre à jour régulièrement les jeux de données éducatifs.</li>

<li>Favoriser la transparence et l'innovation numérique.</li>

<li>Faciliter l'accès aux données pour les chercheurs et développeurs.</li>

</ul>

</div>
""", unsafe_allow_html=True)


# =====================================================
# RECOMMANDATION 5
# =====================================================

st.markdown("""
<div class="reco-card">

<h2>Investir dans l'avenir de l'éducation</h2>

<ul>

<li>Identifier les territoires prioritaires grâce aux analyses de données.</li>

<li>Orienter efficacement les investissements publics.</li>

<li>Garantir une meilleure couverture scolaire à l'échelle nationale.</li>

<li>Promouvoir l'équité dans l'accès aux ressources éducatives.</li>

</ul>

</div>
""", unsafe_allow_html=True)


# =====================================================
# CONCLUSION
# =====================================================

st.markdown("""
<div class="footer-card">

<h2>Conclusion</h2>

<p>

L'analyse des données éducatives met en évidence plusieurs
enjeux majeurs du système éducatif togolais.

Les données ouvertes constituent un puissant levier pour
identifier les besoins prioritaires, orienter les politiques
publiques et améliorer l'équité éducative sur l'ensemble du
territoire national.

Un investissement stratégique dans les infrastructures,
les ressources humaines et le suivi des performances scolaires
contribuera à construire une éducation plus inclusive,
plus accessible et plus efficace pour tous.

</p>

</div>
""", unsafe_allow_html=True)


# =====================================================
# MESSAGE FINAL
# =====================================================

st.write("")
st.write("")

st.success("""
Merci d'avoir exploré le tableau de bord EduData Togo !

Projet réalisé dans le cadre du Data Challenge Education 2026.
""")

# Animation finale
st.balloons()