import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================================
# CONFIGURATION DE LA PAGE
# ==================================================

st.set_page_config(
    page_title="Établissements scolaires",
    layout="wide"
)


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


# ==================================================
# STYLE DES GRAPHIQUES
# ==================================================

def style_fig(fig, title):

    fig.update_layout(
        title=title,
        title_x=0.5,
        template="plotly_white",
        height=500,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0)",
        font=dict(
            color="#10251D",
            size=14
        )
    )

    return fig


# ==================================================
# STYLE CSS
# ==================================================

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


# ==================================================
# CHARGEMENT DES DONNÉES
# ==================================================

try:

    df = pd.read_csv("data/raw/scolaires.csv")

    # ============================================
    # TITRE
    # ============================================

    # Titre
    st.markdown(
    """
    <div class="band">
        <div class="title">
            Établissements scolaires
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
    st.info(
    """
    Cette section présente une analyse des établissements scolaires
    recensés au Togo afin d'identifier leur répartition territoriale
    et leurs principales caractéristiques.
    """
)


    

  


    st.divider()


    # ============================================
    # KPI
    # ============================================

    nb_etablissements = len(df)

    nb_regions = (
        df["region_nom_bdd"].nunique()
        if "region_nom_bdd" in df.columns
        else 0
    )

    nb_categories = (
        df["etablissement_categorie"].nunique()
        if "etablissement_categorie" in df.columns
        else 0
    )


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
    # RÉPARTITION PAR RÉGION
    # ============================================

    st.subheader(
        "Répartition des établissements par région"
    )

    if "region_nom_bdd" in df.columns:

        region = (
            df["region_nom_bdd"]
            .fillna("Non renseigné")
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

    else:
        st.warning(
            "La colonne 'region_nom_bdd' est absente."
        )


    st.divider()


    # ============================================
    # CATÉGORIES
    # ============================================

    st.subheader(
        "Catégories des établissements"
    )

    if "etablissement_categorie" in df.columns:

        categorie = (
            df["etablissement_categorie"]
            .fillna("Non renseigné")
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

    else:
        st.warning(
            "La colonne 'etablissement_categorie' est absente."
        )


    st.divider()


    # ============================================
    # TOP 10 PRÉFECTURES
    # ============================================

    st.subheader(
        "Top 10 des préfectures"
    )

    if "prefecture_nom_bdd" in df.columns:

        prefecture = (
            df["prefecture_nom_bdd"]
            .fillna("Non renseigné")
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

    else:
        st.warning(
            "La colonne 'prefecture_nom_bdd' est absente."
        )


    st.divider()


    # ============================================
    # TYPE DE TERRAIN
    # ============================================

    st.subheader(
        "Type de terrain des établissements"
    )

    if "terrain" in df.columns:

        terrain = (
            df["terrain"]
            .fillna("Non renseigné")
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

    else:
        st.warning(
            "La colonne 'terrain' est absente."
        )


    st.divider()


    # ============================================
    # ANALYSE
    # ============================================

    st.subheader(
        "Analyse des données"
    )

    st.success(
        f"""
Le Togo compte actuellement {nb_etablissements:,}
établissements scolaires répartis dans
{nb_regions} régions administratives.

Les données mettent en évidence la diversité des
établissements scolaires ainsi que des disparités
territoriales entre les différentes préfectures.

Ces informations constituent une aide précieuse
pour orienter les investissements publics et
renforcer la qualité des infrastructures éducatives.
"""
    )


    # ============================================
    # RECOMMANDATIONS
    # ============================================

    st.subheader(
        "Recommandations"
    )

    st.info(
        """
Les données éducatives permettent :

- d'identifier les besoins prioritaires ;

- d'améliorer la répartition des ressources ;

- de renforcer les infrastructures scolaires ;

- de soutenir une prise de décision fondée sur les données ;

- de mieux planifier les investissements dans le secteur de l'éducation.

Une meilleure exploitation des données contribue
directement à l'amélioration de la qualité de
l'éducation au Togo.
"""
    )


# ==================================================
# GESTION DES ERREURS
# ==================================================

except FileNotFoundError:

    st.error(
        "Le fichier 'scolaires.csv' est introuvable."
    )


except pd.errors.EmptyDataError:

    st.error(
        "Le fichier CSV est vide."
    )


except Exception as e:

    st.error(
        f"Une erreur est survenue : {e}"
    )