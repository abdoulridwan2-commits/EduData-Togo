import streamlit as st
import pandas as pd
import plotly.express as px
from src.theme import load_theme


# ==================================================
# CONFIGURATION DE LA PAGE
# ==================================================

st.set_page_config(
    page_title="Établissements scolaires",
    layout="wide"
)

load_theme()


# ==================================================
# PALETTE DE COULEURS
# ==================================================

PALETTE = [
    "#0B4D33",
    "#D9A441",
    "#A8402E",
    "#13795B",
    "#E8B94A"
]


def style_fig(fig, title):

    fig.update_layout(
        title=title,
        title_x=0.5,
        template="plotly_white",
        height=500,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0)",
        font=dict(color="#10251D")
    )

    return fig


# ==================================================
# CHARGEMENT DES DONNÉES
# ==================================================

try:

    df = pd.read_csv("data/raw/scolaires.csv")

    # ============================================
    # TITRE
    # ============================================

    st.title("🏫 Établissements scolaires")

    st.markdown(
        """
        Cette section présente une analyse des établissements
        scolaires recensés au Togo afin d'identifier leur
        répartition territoriale et leurs principales
        caractéristiques.
        """
    )

    st.divider()

    # ============================================
    # KPI
    # ============================================

    nb_etablissements = len(df)

    nb_regions = df["region_nom_bdd"].nunique()

    nb_categories = df[
        "etablissement_categorie"
    ].nunique()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Établissements",
            f"{nb_etablissements:,}"
        )

    with col2:
        st.metric(
            "Régions",
            nb_regions
        )

    with col3:
        st.metric(
            "Catégories",
            nb_categories
        )

    st.divider()


    # ============================================
    # GRAPHIQUE RÉGIONS
    # ============================================

    st.subheader(
        "Répartition des établissements par région"
    )

    region = (
        df["region_nom_bdd"]
        .value_counts()
        .reset_index()
    )

    region.columns = [
        "Région",
        "Nombre"
    ]

    fig_region = px.bar(
        region,
        x="Région",
        y="Nombre",
        text="Nombre",
        color="Région",
        color_discrete_sequence=PALETTE
    )

    fig_region.update_traces(
        textposition="outside"
    )

    fig_region = style_fig(
        fig_region,
        "Nombre d'établissements par région"
    )

    st.plotly_chart(
        fig_region,
        use_container_width=True
    )

    st.divider()


    # ============================================
    # CATÉGORIES
    # ============================================

    st.subheader(
        "Catégories des établissements"
    )

    categorie = (
        df["etablissement_categorie"]
        .astype(str)
        .value_counts()
        .reset_index()
    )

    categorie.columns = [
        "Catégorie",
        "Nombre"
    ]

    fig_cat = px.pie(
        categorie,
        values="Nombre",
        names="Catégorie",
        hole=0.45,
        color_discrete_sequence=PALETTE
    )

    fig_cat = style_fig(
        fig_cat,
        "Répartition des catégories"
    )

    st.plotly_chart(
        fig_cat,
        use_container_width=True
    )

    st.divider()


    # ============================================
    # TOP 10 PRÉFECTURES
    # ============================================

    st.subheader(
        "Top 10 des préfectures"
    )

    prefecture = (
        df["prefecture_nom_bdd"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    prefecture.columns = [
        "Préfecture",
        "Nombre"
    ]

    fig_prefecture = px.bar(
        prefecture,
        x="Préfecture",
        y="Nombre",
        text="Nombre",
        color="Préfecture",
        color_discrete_sequence=PALETTE
    )

    fig_prefecture.update_traces(
        textposition="outside"
    )

    fig_prefecture = style_fig(
        fig_prefecture,
        "Préfectures les plus représentées"
    )

    st.plotly_chart(
        fig_prefecture,
        use_container_width=True
    )

    st.divider()


    # ============================================
    # TYPE DE TERRAIN
    # ============================================

    st.subheader(
        "Type de terrain des établissements"
    )

    terrain = (
        df["terrain"]
        .astype(str)
        .value_counts()
        .reset_index()
    )

    terrain.columns = [
        "Terrain",
        "Nombre"
    ]

    fig_terrain = px.pie(
        terrain,
        values="Nombre",
        names="Terrain",
        hole=0.45,
        color_discrete_sequence=PALETTE
    )

    fig_terrain = style_fig(
        fig_terrain,
        "Répartition des terrains"
    )

    st.plotly_chart(
        fig_terrain,
        use_container_width=True
    )

    st.divider()


    # ============================================
    # ANALYSE
    # ============================================

    st.subheader("Analyse")

    st.success(f"""

Le Togo compte actuellement {nb_etablissements:,}
établissements scolaires répartis dans
{nb_regions} régions administratives.

Les données montrent une diversité des catégories
d'établissements ainsi que des disparités entre les
préfectures.

Ces informations permettent d'orienter les politiques
publiques et les investissements dans le secteur de
l'éducation.

""")


    # ============================================
    # RECOMMANDATIONS
    # ============================================

    st.subheader("Recommandations")

    st.info("""

Les données éducatives permettent :

- d'identifier les besoins prioritaires ;

- d'améliorer la répartition des ressources ;

- de renforcer les infrastructures scolaires ;

- de soutenir une prise de décision fondée sur les données.

Une meilleure exploitation des données contribue
directement à l'amélioration de la qualité de
l'éducation au Togo.

""")


# ==================================================
# ERREURS
# ==================================================

except FileNotFoundError:

    st.error(
        "Le fichier scolaires.csv est introuvable."
    )


except Exception as e:

    st.error(
        f"Une erreur est survenue : {e}"
    )
