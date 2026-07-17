import streamlit as st
import pandas as pd
import plotly.express as px
from src.theme import load_theme


# =====================================================
# CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Infrastructures scolaires",
    page_icon="🏫",
    layout="wide"
)

load_theme()


# =====================================================
# PALETTE DE COULEURS
# =====================================================

PALETTE = [
    "#0b4d33",
    "#13795b",
    "#d9a441",
    "#a8402e",
    "#5f6f67"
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
        plot_bgcolor="rgba(255,255,255,0.8)",
        font=dict(
            color="#10251d",
            size=14
        ),
        title_font=dict(
            size=20,
            color="#0b4d33"
        )
    )

    return fig


# =====================================================
# TITRE
# =====================================================

st.title("🏫 Infrastructures scolaires")

st.markdown("""
Cette section permet d'analyser les infrastructures
scolaires au Togo afin d'identifier les besoins
prioritaires en matière d'investissement.
""")


# =====================================================
# CHARGEMENT DES DONNEES
# =====================================================

try:

    df_elec = pd.read_csv(
        "data/raw/delectrification.csv"
    )

    df_toilette = pd.read_csv(
        "data/raw/toilettes-.csv"
    )

    df_scolaire = pd.read_csv(
        "data/raw/scolaires.csv"
    )


    # =================================================
    # KPI
    # =================================================

    nb_elec = len(df_elec)

    nb_toilette = len(df_toilette)

    if "terrain_sport" in df_scolaire.columns:

        nb_terrain = (
            df_scolaire["terrain_sport"]
            .notna()
            .sum()
        )

    else:

        nb_terrain = 0


    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Électrification",
            f"{nb_elec:,}"
        )

    with col2:

        st.metric(
            "Toilettes",
            f"{nb_toilette:,}"
        )

    with col3:

        st.metric(
            "Terrains de sport",
            f"{nb_terrain:,}"
        )


    st.divider()


    # =================================================
    # ELECTRIFICATION PAR REGION
    # =================================================

    st.subheader(
        "Électrification par région"
    )

    if "region_nom_bdd" in df_elec.columns:

        region = (

            df_elec["region_nom_bdd"]

            .value_counts()

            .reset_index()

        )

        region.columns = [

            "Région",

            "Nombre"

        ]

        fig = px.bar(

            region,

            x="Région",

            y="Nombre",

            color="Nombre",

            color_continuous_scale="greens",

            title="Répartition des infrastructures électriques"

        )

        st.plotly_chart(
            style_fig(fig),
            use_container_width=True
        )


    st.divider()


    # =================================================
    # PREFECTURES
    # =================================================

    st.subheader(
        "Préfectures les plus équipées"
    )

    if "prefecture_nom_bdd" in df_elec.columns:

        prefecture = (

            df_elec["prefecture_nom_bdd"]

            .value_counts()

            .head(15)

            .reset_index()

        )

        prefecture.columns = [

            "Préfecture",

            "Nombre"

        ]

        fig = px.bar(

            prefecture,

            x="Préfecture",

            y="Nombre",

            color="Nombre",

            title="Top 15 des préfectures"

        )

        st.plotly_chart(
            style_fig(fig),
            use_container_width=True
        )


    st.divider()


    # =================================================
    # FONCTION DES BATIMENTS
    # =================================================

    st.subheader(
        "Fonction des bâtiments"
    )

    if "batiment_fonction" in df_elec.columns:

        fonction = (

            df_elec["batiment_fonction"]

            .astype(str)

            .value_counts()

            .head(10)

            .reset_index()

        )

        fonction.columns = [

            "Fonction",

            "Nombre"

        ]


        fig = px.pie(

            fonction,

            names="Fonction",

            values="Nombre",

            hole=0.4,

            color_discrete_sequence=PALETTE,

            title="Types de bâtiments"

        )


        st.plotly_chart(
            style_fig(fig),
            use_container_width=True
        )


    st.divider()


    # =================================================
    # TOILETTES
    # =================================================

    st.subheader(
        "Toilettes scolaires"
    )

    if "region_nom_bdd" in df_toilette.columns:

        toilette = (

            df_toilette["region_nom_bdd"]

            .value_counts()

            .reset_index()

        )

        toilette.columns = [

            "Région",

            "Nombre"

        ]


        fig = px.bar(

            toilette,

            x="Région",

            y="Nombre",

            color="Nombre",

            title="Répartition des toilettes scolaires"

        )


        st.plotly_chart(
            style_fig(fig),
            use_container_width=True
        )


    st.divider()


    # =================================================
    # TERRAINS DE SPORT
    # =================================================

    st.subheader(
        "Terrains de sport"
    )

    if "terrain_sport" in df_scolaire.columns:

        terrain = (

            df_scolaire["terrain_sport"]

            .astype(str)

            .value_counts()

            .reset_index()

        )


        terrain.columns = [

            "Terrain",

            "Nombre"

        ]


        fig = px.pie(

            terrain,

            names="Terrain",

            values="Nombre",

            hole=0.4,

            title="Répartition des terrains de sport",

            color_discrete_sequence=PALETTE

        )


        st.plotly_chart(
            style_fig(fig),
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

• {nb_elec:,} infrastructures scolaires ont été recensées.

• {nb_toilette:,} données relatives aux toilettes scolaires sont disponibles.

• {nb_terrain:,} établissements disposent d'informations sur les terrains de sport.


Ces indicateurs permettent d'identifier les régions les mieux équipées ainsi que celles nécessitant davantage d'investissements publics.

"""
    )


    # =================================================
    # RECOMMANDATIONS
    # =================================================

    st.subheader(
        "Recommandations"
    )


    st.info(

        """

Les investissements futurs devraient privilégier :

- L'amélioration des infrastructures sanitaires.

- L'électrification des établissements insuffisamment équipés.

- Le développement des infrastructures sportives.

- Une meilleure répartition des équipements entre les régions.

- Un suivi régulier des infrastructures scolaires.

Ces analyses constituent une aide à la décision pour les politiques publiques en matière d'éducation.

"""

    )


# =====================================================
# ERREURS
# =====================================================

except FileNotFoundError:

    st.error(
        "Un ou plusieurs fichiers CSV sont introuvables."
    )


except Exception as e:

    st.error(
        f"Une erreur est survenue : {e}"
    )