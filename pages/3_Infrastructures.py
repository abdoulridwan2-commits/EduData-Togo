import streamlit as st
import pandas as pd
import plotly.express as px



# =====================================================
# CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Infrastructures scolaires",
    
)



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

# ===================================================
# style
# ===================================================

# ===================================================
# STYLE
# ===================================================

st.markdown("""
<style>

.stApp{
    background-color:white;
}

.block-container{
    max-width:1100px;
}

.chalk-band{
    background: linear-gradient(
        135deg,
        rgba(11,77,51,0.98),
        rgba(8,33,22,0.95)
    );
    border-radius:18px;
    padding:40px;
    text-align:center;
    margin-bottom:20px;
    box-shadow:0 20px 50px rgba(5,38,23,0.35);
}

.chalk-band h1{
    color:white;
    margin:0;
    font-size:45px;
}

</style>
""", unsafe_allow_html=True)
            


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



st.markdown(
"""
<div class="chalk-band">
    <h1>
        Infrastructures scolaires
    </h1>
</div>
""",
unsafe_allow_html=True
)

st.info(
"""
Cette section permet d'analyser les infrastructures scolaires au Togo afin d'identifier les besoins prioritaires en matière d'investissement.
"""
)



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


    df_biblio = pd.read_csv(
        "data/raw/bibliotheques.csv"
    )



    # =================================================
    # KPI
    # =================================================


    nb_elec = len(df_elec)

    nb_toilette = len(df_toilette)

    nb_biblio = len(df_biblio)



    if "terrain_sport" in df_scolaire.columns:

        nb_terrain = (
            df_scolaire["terrain_sport"]
            .notna()
            .sum()
        )

    else:

        nb_terrain = 0



    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.metric(
            " Électrification",
            f"{nb_elec:,}"
        )


    with col2:

        st.metric(
            " Toilettes",
            f"{nb_toilette:,}"
        )


    with col3:

        st.metric(
            " Bibliothèques",
            f"{nb_biblio:,}"
        )


    with col4:

        st.metric(
            " Terrains de sport",
            f"{nb_terrain:,}"
        )



    st.divider()



    # =================================================
    # ELECTRIFICATION PAR REGION
    # =================================================

    st.subheader(
        " Électrification par région"
    )


    if "region_nom_bdd" in df_elec.columns:


        region = (
            df_elec["region_nom_bdd"]
            .fillna("Non renseigné")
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
            .fillna("Non renseigné")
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
        " Fonction des bâtiments"
    )


    if "batiment_fonction" in df_elec.columns:


        fonction = (
            df_elec["batiment_fonction"]
            .fillna("Non renseigné")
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
        " Toilettes scolaires"
    )


    if "region_nom_bdd" in df_toilette.columns:


        toilette = (
            df_toilette["region_nom_bdd"]
            .fillna("Non renseigné")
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
            title="Répartition des toilettes scolaires",
            color_continuous_scale="greens"
        )


        st.plotly_chart(
            style_fig(fig),
            use_container_width=True
        )

    st.divider()


    # =================================================
    # BIBLIOTHÈQUES SCOLAIRES
    # =================================================

    st.subheader(
        "Bibliothèques scolaires"
    )

    # Nombre total des bibliothèques

    nb_biblio = len(df_biblio)

    st.metric(
        "Nombre de bibliothèques recensées",
        f"{nb_biblio:,}"
    )


    # ---------------------------------------------
    # Répartition des bibliothèques par région
    # ---------------------------------------------

    if "region_nom_bdd" in df_biblio.columns:

        biblio_region = (
            df_biblio["region_nom_bdd"]
            .fillna("Non renseigné")
            .value_counts()
            .reset_index()
        )

        biblio_region.columns = [
            "Région",
            "Nombre"
        ]


        fig_biblio = px.bar(
            biblio_region,
            x="Région",
            y="Nombre",
            color="Nombre",
            title="Bibliothèques scolaires par région",
            color_continuous_scale="greens"
        )


    st.plotly_chart(
            style_fig(fig_biblio),
            use_container_width=True
        )


    else:

    st.warning(
            "La colonne 'region_nom_bdd' est absente."
        )


    st.divider()


    # ---------------------------------------------
    # Top 10 des préfectures
    # ---------------------------------------------

    st.subheader(
        "Top 10 des préfectures"
    )


    if "prefecture_nom_bdd" in df_biblio.columns:

        prefecture_biblio = (
            df_biblio["prefecture_nom_bdd"]
            .fillna("Non renseigné")
            .value_counts()
            .head(10)
            .reset_index()
        )


        prefecture_biblio.columns = [
            "Préfecture",
            "Nombre"
        ]


        fig_pref = px.pie(
            prefecture_biblio,
            names="Préfecture",
            values="Nombre",
            hole=0.4,
            title="Répartition des bibliothèques scolaires",
            color_discrete_sequence=PALETTE
        )


        st.plotly_chart(
            style_fig(fig_pref),
            use_container_width=True
        )


    else:

        st.warning(
            "La colonne 'prefecture_nom_bdd' est absente."
        )


    st.divider()

   


# Top préfectures

st.subheader("Top des préfectures")

if "prefecture_nom_bdd" in df_biblio.columns:

    prefecture_biblio = (
        df_biblio["prefecture_nom_bdd"]
        .fillna("Non renseigné")
        .value_counts()
        .head(10)
        .reset_index()
    )

    prefecture_biblio.columns = [
        "Préfecture",
        "Nombre"
    ]


    fig_pref = px.pie(
        prefecture_biblio,
        names="Préfecture",
        values="Nombre",
        hole=0.4,
        title="Répartition des bibliothèques",
        color_discrete_sequence=PALETTE
    )

    st.plotly_chart(
        style_fig(fig_pref),
        use_container_width=True
    )

    st.divider()



    # =================================================
    # TERRAINS DE SPORT
    # =================================================


    st.subheader(
        " Terrains de sport"
    )


    if "terrain_sport" in df_scolaire.columns:


        terrain = (
            df_scolaire["terrain_sport"]
            .fillna("Non renseigné")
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


    else:

        st.warning(
            "La colonne terrain_sport n'existe pas."
        )



    st.divider()



    # =================================================
    # ANALYSE DES DONNEES
    # =================================================


    st.subheader(
        " Analyse des données"
    )


    st.success(
        f"""
### Résumé des infrastructures scolaires

 **{nb_elec:,}**
infrastructures liées à l'électrification scolaire recensées.

 **{nb_toilette:,}**
données relatives aux toilettes scolaires disponibles.

 **{nb_biblio:,}**
enregistrements concernant les bibliothèques scolaires.

 **{nb_terrain:,}**
établissements disposent d'informations sur les terrains de sport.


Ces indicateurs permettent d'identifier les zones
les mieux équipées et celles nécessitant des
investissements prioritaires.
"""
    )



    # =================================================
    # RECOMMANDATIONS
    # =================================================


    st.subheader(
        " Recommandations"
    )


    st.info(
        """
### Priorités d'amélioration :

✅ Renforcer l'accès à l'électricité dans les établissements scolaires.

✅ Améliorer les infrastructures sanitaires (toilettes).

✅ Développer les bibliothèques scolaires afin de favoriser
l'accès aux ressources éducatives.

✅ Construire davantage d'infrastructures sportives.

✅ Réduire les disparités entre les régions.

✅ Mettre en place un suivi régulier des équipements scolaires.


Ces analyses peuvent accompagner les décisions publiques
dans le domaine de l'éducation au Togo.
"""
    )



# =====================================================
# GESTION DES ERREURS
# =====================================================


except FileNotFoundError as e:

    st.error(
        f"""
❌ Fichier introuvable :

{e}

Vérifie que les fichiers existent bien dans :
data/raw/
"""
    )


except pd.errors.EmptyDataError:

    st.error(
        "❌ Un fichier CSV est vide."
    )


except Exception as e:

    st.error(
        f"""
❌ Une erreur est survenue :

{e}
"""
    )