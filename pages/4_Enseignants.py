import streamlit as st
import pandas as pd
import plotly.express as px
from src.theme import load_theme

#==================================================
# CONFIGURATION
#==================================================

st.set_page_config(
    page_title="Enseignants",
    layout="wide"
)

load_theme()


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


#==================================================
# DONNEES
#==================================================

try:

    df = pd.read_csv("data/raw/etablissements-scolaires-professeurs (1).csv")

    st.title(" Enseignants")

    st.markdown(
        """
        Cette section permet d'analyser les caractéristiques
        des enseignants recensés au Togo afin d'identifier
        leurs profils, leurs qualifications et leurs besoins.
        """
    )

    st.divider()

    #==================================================
    # KPI
    #==================================================

    nb_enseignants = len(df)

    nb_regions = df["region_nom_bdd"].nunique()

    nb_matieres = df["matiere"].nunique()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Enseignants",
            f"{nb_enseignants:,}"
        )

    with col2:
        st.metric(
            "Régions",
            nb_regions
        )

    with col3:
        st.metric(
            "Matières",
            nb_matieres
        )

    st.divider()


    #==================================================
    # GENRE
    #==================================================

    st.subheader("Répartition des enseignants par genre")

    genre = (
        df["prof_genre"]
        .astype(str)
        .value_counts()
        .reset_index()
    )

    genre.columns = ["Genre", "Nombre"]

    fig = px.pie(
        genre,
        values="Nombre",
        names="Genre",
        hole=0.45,
        color_discrete_sequence=PALETTE
    )

    fig = style_fig(
        fig,
        "Genre des enseignants"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


    #==================================================
    # REGIONS
    #==================================================

    st.subheader(
        "Répartition des enseignants par région"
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

    fig = px.bar(
        region,
        x="Région",
        y="Nombre",
        text="Nombre",
        color="Région",
        color_discrete_sequence=PALETTE
    )

    fig = style_fig(
        fig,
        "Nombre d'enseignants par région"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )



    #==================================================
    # CONTRAT
    #==================================================

    st.subheader(
        "Type de contrat"
    )

    contrat = (
        df["contrat_type"]
        .astype(str)
        .value_counts()
        .reset_index()
    )

    contrat.columns = [
        "Contrat",
        "Nombre"
    ]

    fig = px.bar(
        contrat,
        x="Contrat",
        y="Nombre",
        text="Nombre",
        color="Contrat",
        color_discrete_sequence=PALETTE
    )

    fig = style_fig(
        fig,
        "Type de contrat"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


    #==================================================
    # DIPLOMES
    #==================================================

    st.subheader(
        "Diplômes académiques"
    )

    diplome = (
        df["diplome_academique"]
        .astype(str)
        .value_counts()
        .head(10)
        .reset_index()
    )

    diplome.columns = [
        "Diplôme",
        "Nombre"
    ]

    fig = px.bar(
        diplome,
        x="Diplôme",
        y="Nombre",
        text="Nombre",
        color="Diplôme",
        color_discrete_sequence=PALETTE
    )

    fig = style_fig(
        fig,
        "Top 10 des diplômes"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


    #==================================================
    # TECHNOLOGIES
    #==================================================

    st.subheader(
        "Accès aux outils technologiques"
    )

    techno = (
        df["technologie"]
        .astype(str)
        .value_counts()
        .reset_index()
    )

    techno.columns = [
        "Technologie",
        "Nombre"
    ]

    fig = px.pie(
        techno,
        values="Nombre",
        names="Technologie",
        hole=0.45,
        color_discrete_sequence=PALETTE
    )

    fig = style_fig(
        fig,
        "Outils technologiques"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


    #==================================================
    # MATIERES
    #==================================================

    st.subheader(
        "Matières enseignées"
    )

    matiere = (
        df["matiere"]
        .astype(str)
        .value_counts()
        .head(10)
        .reset_index()
    )

    matiere.columns = [
        "Matière",
        "Nombre"
    ]

    fig = px.bar(
        matiere,
        x="Matière",
        y="Nombre",
        text="Nombre",
        color="Matière",
        color_discrete_sequence=PALETTE
    )

    fig = style_fig(
        fig,
        "Top 10 des matières enseignées"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


    #==================================================
    # ANALYSE
    #==================================================

    st.subheader("Analyse")

    st.success(f"""
Le fichier contient {nb_enseignants:,} enseignants
répartis dans {nb_regions} régions du Togo.

Les données permettent d'analyser le profil des
enseignants, leurs qualifications, leurs conditions
de travail ainsi que leur accès aux technologies.
""")


    #==================================================
    # RECOMMANDATIONS
    #==================================================

    st.subheader("Recommandations")

    st.info("""
Les données suggèrent de :

- renforcer les formations des enseignants ;

- améliorer l'accès aux outils numériques ;

- promouvoir une meilleure répartition des enseignants ;

- soutenir les besoins pédagogiques des établissements ;

- utiliser les données pour orienter les politiques éducatives.

Une meilleure compréhension du profil des enseignants
permet d'améliorer la qualité de l'enseignement au Togo.
""")


except FileNotFoundError:

    st.error(
        "Le fichier professeurs.csv est introuvable."
    )

except Exception as e:

    st.error(
        f"Une erreur est survenue : {e}"
    )