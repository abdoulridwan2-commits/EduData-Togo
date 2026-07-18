import streamlit as st
import pandas as pd
import plotly.express as px


# =====================================================
# CONFIGURATION DE LA PAGE
# =====================================================

st.set_page_config(
    page_title="Indicateurs éducatifs",
    layout="wide"
)


# =====================================================
# STYLE CSS
# =====================================================
st.markdown("""
<style>

.band{
    background:linear-gradient(135deg,#0B4D33,#082116);
    border-radius:20px;
    padding:40px;
    text-align:center;
    margin-bottom:20px;
}

.title{
    color:white;
    font-size:48px;
    font-weight:bold;
    margin-bottom:15px;
}

.subtitle{
    color:#F6F1E4;
    font-size:18px;
    line-height:1.6;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# PALETTE DE COULEURS
# =====================================================

PALETTE = [
    "#0B4D33",
    "#13795B",
    "#D9A441",
    "#A8402E",
    "#5F6F67"
]


# =====================================================
# STYLE DES GRAPHIQUES
# =====================================================

def style_fig(fig):

    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        height=500,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.9)",
        font=dict(
            color="#10251D",
            size=14
        )
    )

    return fig


# =====================================================
# TITRE
# =====================================================

st.markdown(
"""
<div class="band">
    <div class="title">
        Indicateurs éducatifs du Togo
    </div>
</div>
""",
unsafe_allow_html=True
)
st.info(
"""
Cette page présente les principaux indicateurs éducatifs
du Togo et permet d'explorer leur évolution au fil des années.

Les données ouvertes constituent un outil précieux pour le
suivi des politiques éducatives et l'identification des
priorités nationales.
"""
)

st.divider()


# =====================================================
# CHARGEMENT DES DONNÉES
# =====================================================

try:

    df = pd.read_csv("data/metadata-tgo.csv")

    # Suppression de la première ligne descriptive
    df = df.iloc[1:].reset_index(drop=True)

    # Conversion des années
    df["year"] = pd.to_numeric(
        df["year"],
        errors="coerce"
    )


    # =================================================
    # KPI
    # =================================================

    nb_observations = len(df)
    nb_indicateurs = df["indicator_id"].nunique()
    nb_annees = df["year"].nunique()
    nb_types = df["type"].nunique()


    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Observations",
            f"{nb_observations:,}"
        )

    with col2:
        st.metric(
            "Indicateurs",
            nb_indicateurs
        )

    with col3:
        st.metric(
            "Années",
            nb_annees
        )

    with col4:
        st.metric(
            "Types",
            nb_types
        )

    st.divider()


    # =================================================
    # APERÇU DES DONNÉES
    # =================================================

    st.subheader("Aperçu des données")

    st.dataframe(
        df.head(10),
        use_container_width=True,
        height=350
    )

    st.divider()


    # =================================================
    # TOP 15 DES INDICATEURS
    # =================================================

    st.subheader(
        "Top 15 des indicateurs éducatifs"
    )

    indicateurs = (
        df["indicator_id"]
        .value_counts()
        .head(15)
        .reset_index()
    )

    indicateurs.columns = [
        "Indicateur",
        "Nombre"
    ]

    fig_indicateurs = px.bar(
        indicateurs,
        x="Indicateur",
        y="Nombre",
        color="Nombre",
        color_continuous_scale="greens",
        title="Indicateurs les plus représentés"
    )

    st.plotly_chart(
        style_fig(fig_indicateurs),
        use_container_width=True
    )

    st.divider()


    # =================================================
    # RÉPARTITION PAR ANNÉE
    # =================================================

    st.subheader(
        "Répartition des observations par année"
    )

    annees = (
        df["year"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    annees.columns = [
        "Année",
        "Nombre"
    ]

    fig_annees = px.bar(
        annees,
        x="Année",
        y="Nombre",
        color="Nombre",
        color_continuous_scale="blues",
        title="Nombre d'observations par année"
    )

    st.plotly_chart(
        style_fig(fig_annees),
        use_container_width=True
    )

    st.divider()


    # =================================================
    # TYPES DE MÉTADONNÉES
    # =================================================

    st.subheader(
        "Types de métadonnées"
    )

    types = (
        df["type"]
        .value_counts()
        .reset_index()
    )

    types.columns = [
        "Type",
        "Nombre"
    ]

    fig_types = px.pie(
        types,
        values="Nombre",
        names="Type",
        hole=0.4,
        color_discrete_sequence=PALETTE,
        title="Répartition des types"
    )

    st.plotly_chart(
        style_fig(fig_types),
        use_container_width=True
    )

    st.divider()


    # =================================================
    # EXPLORATION DES DONNÉES
    # =================================================

    st.subheader(
        "Explorer les données"
    )

    col1, col2 = st.columns(2)

    with col1:

        annee = st.selectbox(
            "Choisir une année",
            sorted(
                df["year"]
                .dropna()
                .unique()
            )
        )

    with col2:

        indicateur = st.selectbox(
            "Choisir un indicateur",
            sorted(
                df["indicator_id"]
                .unique()
            )
        )

    filtre = df[
        (df["year"] == annee)
        &
        (df["indicator_id"] == indicateur)
    ]

    st.dataframe(
        filtre,
        use_container_width=True
    )

    st.divider()


    # =================================================
    # ANALYSE
    # =================================================

    st.subheader(
        "Analyse des données"
    )

    st.success(
        f"""
Le fichier contient actuellement {nb_observations:,}
observations couvrant {nb_annees} années et
{nb_indicateurs} indicateurs éducatifs.

Ces données permettent de suivre l'évolution des
performances du système éducatif togolais et
d'identifier les principaux enjeux du secteur.
"""
    )

    st.divider()


    # =================================================
    # RECOMMANDATIONS
    # =================================================

    st.subheader(
        "Recommandations"
    )

    st.info(
        """
Les données éducatives permettent :

- d'améliorer le suivi des indicateurs ;

- de renforcer les politiques publiques ;

- d'identifier les besoins prioritaires ;

- de soutenir une prise de décision fondée sur les données ;

- de mieux planifier les investissements dans le secteur éducatif.

Une exploitation régulière des données ouvertes
contribue au développement d'une éducation plus
inclusive et plus efficace.
"""
    )

    st.divider()


    # =================================================
    # CONCLUSION
    # =================================================

    st.subheader(
        "Conclusion"
    )

    st.success(
        """
Les indicateurs éducatifs constituent un levier
essentiel pour analyser les progrès réalisés et
orienter les stratégies nationales en matière
d'éducation.

L'utilisation des données ouvertes favorise une
meilleure compréhension des enjeux éducatifs et
permet de proposer des solutions adaptées aux
besoins du système éducatif togolais.
"""
    )


# =====================================================
# GESTION DES ERREURS
# =====================================================

except FileNotFoundError:

    st.error(
        "Le fichier 'metadata-tgo.csv' est introuvable."
    )


except pd.errors.EmptyDataError:

    st.error(
        "Le fichier CSV est vide."
    )


except Exception as e:

    st.error(
        f"Une erreur est survenue : {e}"
    )