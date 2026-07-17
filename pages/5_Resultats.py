import streamlit as st
import pandas as pd
import plotly.express as px
from src.theme import load_theme

# =====================================================
# CONFIGURATION DE LA PAGE
# =====================================================

st.set_page_config(
    page_title="Résultats scolaires",
    page_icon="",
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
    padding:35px;
    border-radius:25px;
    color:white;
    text-align:center;
    box-shadow:0px 8px 20px rgba(0,0,0,0.15);
}

/* Cartes des sections */
.result-card{
    background:white;
    padding:25px;
    border-radius:25px;
    box-shadow:0px 8px 20px rgba(0,0,0,0.1);
    margin-bottom:25px;
}

/* Carte de conclusion */
.footer-card{
    background: linear-gradient(to right,#10B981,#06B6D4);
    padding:30px;
    border-radius:25px;
    color:white;
    box-shadow:0px 8px 20px rgba(0,0,0,0.15);
}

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

<h1>Résultats scolaires</h1>

<h3>Analyse des indicateurs éducatifs du Togo</h3>

<p>
Cette section permet d'explorer les résultats scolaires et les
principaux indicateurs éducatifs afin d'identifier les défis et
les opportunités d'amélioration du système éducatif togolais.
</p>

</div>
""", unsafe_allow_html=True)


st.write("")
st.write("")


# =====================================================
# CHARGEMENT DES DONNÉES
# =====================================================

try:

    df = pd.read_csv("data/raw/observationdata-aqbqam (1).csv")

    # =================================================
    # INDICATEURS CLÉS
    # =================================================

    st.subheader(" Indicateurs clés")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Nombre d'observations",
            len(df)
        )

    with col2:
        st.metric(
            "Nombre de colonnes",
            len(df.columns)
        )

    with col3:
        st.metric(
            "Variables disponibles",
            df.shape[1]
        )


    st.write("")
    st.divider()

    # =================================================
    # APERÇU DES DONNÉES
    # =================================================

    st.subheader(" Aperçu des données")

    st.dataframe(
        df.head(),
        use_container_width=True
    )

    st.divider()

    # =================================================
    # ANALYSE DYNAMIQUE
    # =================================================

    st.subheader(" Analyse des données")

    colonne = st.selectbox(
        "Choisissez une colonne à analyser :",
        df.columns
    )

    valeurs = (
        df[colonne]
        .astype(str)
        .value_counts()
        .head(15)
        .reset_index()
    )

    valeurs.columns = [
        colonne,
        "Nombre"
    ]

    fig = px.bar(
        valeurs,
        x=colonne,
        y="Nombre",
        text="Nombre",
        title=f"Répartition des valeurs de {colonne}"
    )

    fig.update_layout(
        height=500,
        title_x=0.5
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


    st.divider()

    # =================================================
    # OBSERVATIONS
    # =================================================

    st.markdown("""
    <div class="result-card">

    <h2> Principales observations</h2>

    <ul>

    <li>Les données éducatives permettent de mieux comprendre l'évolution du système éducatif togolais.</li>

    <li>L'analyse des indicateurs met en évidence des besoins spécifiques nécessitant des investissements ciblés.</li>

    <li>Les résultats scolaires constituent un élément essentiel pour orienter les politiques publiques éducatives.</li>

    </ul>

    </div>
    """, unsafe_allow_html=True)


    # =================================================
    # ANALYSE
    # =================================================

    st.markdown("""
    <div class="result-card">

    <h2> Analyse des résultats</h2>

    <p>

    Les indicateurs éducatifs constituent un outil précieux
    d'aide à la décision. Leur analyse permet d'identifier
    les progrès réalisés, les disparités observées ainsi que
    les défis restant à relever pour garantir une éducation
    de qualité à tous les apprenants.

    </p>

    </div>
    """, unsafe_allow_html=True)


    # =================================================
    # RECOMMANDATIONS
    # =================================================

    st.markdown("""
    <div class="result-card">

    <h2> Recommandations</h2>

    <ul>

    <li>Renforcer le suivi des indicateurs éducatifs.</li>

    <li>Poursuivre les investissements dans les infrastructures scolaires.</li>

    <li>Favoriser une prise de décision fondée sur les données.</li>

    <li>Réduire les disparités territoriales en matière d'éducation.</li>

    </ul>

    </div>
    """, unsafe_allow_html=True)


    # =================================================
    # CONCLUSION
    # =================================================

    st.markdown("""
    <div class="footer-card">

    <h2>Conclusion</h2>

    <p>

    Les résultats scolaires et les indicateurs éducatifs
    jouent un rôle fondamental dans l'amélioration du système
    éducatif togolais.

    Grâce aux données ouvertes, il devient possible d'identifier
    les besoins prioritaires, de mesurer les progrès réalisés
    et de proposer des solutions concrètes pour une éducation
    plus inclusive et plus équitable.

    </p>

    </div>
    """, unsafe_allow_html=True)


# =====================================================
# GESTION DES ERREURS
# =====================================================

except FileNotFoundError:

    st.error(
        "Le fichier observationdata.csv est introuvable."
    )

except Exception as e:

    st.error(
        f"Une erreur est survenue : {e}"
    )