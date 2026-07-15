import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# CONFIGURATION DE LA PAGE
# =====================================================

st.set_page_config(
    page_title="Infrastructures scolaires",
    page_icon="",
    layout="wide"
)

# =====================================================
# STYLE CSS (identique aux autres pages)
# =====================================================

st.markdown("""
<style>
:root {
    --paper: #F6F1E4;
    --ink: #1F2A22;
    --ink-soft: #4A554D;
    --green: #0B4D33;
    --ochre: #D9A441;
    --clay: #A8402E;
    --gold: #E8B94A;
    --card-bg: rgba(255, 253, 246, 0.72);
}

/* ===== Arrière-plan "mesh gradient" animé ===== */
.stApp {
    background:
        radial-gradient(circle at 12% 15%, rgba(11,77,51,0.35) 0%, transparent 38%),
        radial-gradient(circle at 88% 8%, rgba(216,164,65,0.35) 0%, transparent 40%),
        radial-gradient(circle at 75% 80%, rgba(168,64,46,0.28) 0%, transparent 42%),
        radial-gradient(circle at 15% 85%, rgba(11,77,51,0.22) 0%, transparent 40%),
        var(--paper);
    background-size: 200% 200%, 200% 200%, 200% 200%, 200% 200%, auto;
    animation: driftMesh 22s ease-in-out infinite alternate;
}
@keyframes driftMesh {
    0%   { background-position: 0% 0%, 100% 0%, 100% 100%, 0% 100%, 0 0; }
    100% { background-position: 15% 10%, 85% 15%, 90% 85%, 10% 90%, 0 0; }
}

.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

/* ===== Titres ===== */
h1 {
    color: var(--green);
    text-align: center;
    font-weight: 800;
}
h3 {
    color: var(--green);
    font-weight: 700;
}

/* ===== Texte d'intro ===== */
.intro-text {
    text-align: center;
    color: var(--ink-soft);
    font-size: 16px;
    max-width: 700px;
    margin: 0 auto 30px;
}

/* ===== KPI en verre dépoli ===== */
div[data-testid="metric-container"] {
    background: var(--card-bg);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.5);
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 10px 24px rgba(31,42,34,0.10);
}
div[data-testid="column"]:nth-child(1) div[data-testid="metric-container"] { border-top: 4px solid var(--green); }
div[data-testid="column"]:nth-child(2) div[data-testid="metric-container"] { border-top: 4px solid var(--ochre); }
div[data-testid="column"]:nth-child(3) div[data-testid="metric-container"] { border-top: 4px solid var(--clay); }

/* ===== Sidebar ===== */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0B4D33, #08381F);
}
section[data-testid="stSidebar"] * {
    color: #FBF6EA;
}

/* ===== DataFrame ===== */
[data-testid="stDataFrame"] {
    border-radius: 14px;
    overflow: hidden;
    box-shadow: 0 10px 24px rgba(31,42,34,0.10);
}

/* ===== Success / Info / Warning en verre dépoli ===== */
div[data-testid="stAlert"] {
    background: var(--card-bg) !important;
    backdrop-filter: blur(10px);
    border-radius: 14px;
    border-left: 5px solid var(--green);
    box-shadow: 0 10px 24px rgba(31,42,34,0.10);
}

/* ===== Diviseurs plus discrets ===== */
hr {
    border-color: rgba(11,77,51,0.15) !important;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# PALETTE PLOTLY (harmonisée avec le thème)
# =====================================================

PALETTE = ["#0B4D33", "#D9A441", "#A8402E", "#4A8F6B", "#E8B94A", "#7A2E22", "#2E7D5B", "#C98A2E"]

def style_fig(fig):
    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        height=500,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,253,246,0.4)",
        font=dict(color="#1F2A22"),
        title_font=dict(color="#0B4D33", size=18),
        colorway=PALETTE
    )
    return fig


# =====================================================
# TITRE
# =====================================================

st.title(" Infrastructures scolaires")

st.markdown("""
<p class="intro-text">
Analyse des infrastructures scolaires au Togo afin
d'identifier les besoins prioritaires en matière
d'investissement.
</p>
""", unsafe_allow_html=True)

# =====================================================
# CHARGEMENT DES DONNEES
# =====================================================

try:

    df_elec = pd.read_csv("data/raw/delectrification.csv")
    df_toilette = pd.read_csv("data/raw/toilettes-.csv")
    df_scolaire = pd.read_csv("data/raw/scolaires.csv")

    # =====================================================
    # KPI
    # =====================================================

    nb_elec = len(df_elec)
    nb_toilette = len(df_toilette)

    # Terrain de sport
    nb_terrain = 0

    if "terrain_sport" in df_scolaire.columns:
        nb_terrain = (
            df_scolaire["terrain_sport"]
            .notna()
            .sum()
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(" Électrification", f"{nb_elec:,}")

    with col2:
        st.metric(" Toilettes", f"{nb_toilette:,}")

    with col3:
        st.metric(" Terrains de sport", f"{nb_terrain:,}")

    st.divider()

    # =====================================================
    # ELECTRIFICATION
    # =====================================================

    st.subheader(" Électrification des établissements")

    st.write(f"Nombre total des données recensées : {nb_elec:,}")

    st.dataframe(df_elec.head(), use_container_width=True)

    st.divider()

    # =====================================================
    # TOILETTES
    # =====================================================

    st.subheader(" Toilettes scolaires")

    st.write(f"Nombre total des données recensées : {nb_toilette:,}")

    st.dataframe(df_toilette.head(), use_container_width=True)

    st.divider()

    # =====================================================
    # TERRAINS DE SPORT
    # =====================================================

    st.subheader("Terrains de sport")

    if "terrain_sport" in df_scolaire.columns:

        terrain_count = (
            df_scolaire["terrain_sport"]
            .astype(str)
            .value_counts()
            .reset_index()
        )

        terrain_count.columns = ["Terrain", "Nombre"]

        fig = px.pie(
            terrain_count,
            values="Nombre",
            names="Terrain",
            hole=0.4,
            title="Répartition des terrains de sport",
            color_discrete_sequence=PALETTE
        )

        fig = style_fig(fig)

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.warning("La colonne 'terrain_sport' n'existe pas.")

    st.divider()

    # =====================================================
    # ANALYSE
    # =====================================================

    st.subheader(" Analyse")

    st.success(f"""
- {nb_elec:,} enregistrements sont disponibles concernant
  l'électrification des établissements.

- {nb_toilette:,} enregistrements concernent les toilettes
  scolaires.

- {nb_terrain:,} établissements disposent d'informations
  relatives aux terrains de sport.

Ces données permettent d'identifier les établissements
présentant des déficits en infrastructures essentielles.
""")

    # =====================================================
    # RECOMMANDATIONS
    # =====================================================

    st.subheader(" Recommandations")

    st.info("""
Les investissements futurs devraient privilégier :

- l'amélioration des infrastructures sanitaires ;
- l'électrification des établissements non desservis ;
- le développement des infrastructures sportives ;
- le suivi des établissements les moins équipés.

Une meilleure répartition des infrastructures contribue
directement à l'amélioration des conditions d'apprentissage
des élèves.
""")


except FileNotFoundError:
    st.error("Un ou plusieurs fichiers CSV sont introuvables.")


except Exception as e:
    st.error(f"Une erreur est survenue : {e}")