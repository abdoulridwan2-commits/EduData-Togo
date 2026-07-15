import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------
# Configuration de la page
# ---------------------------------------------------
st.set_page_config(
    page_title="Établissements scolaires",
    page_icon="",
    layout="wide"
)

# ---------------------------------------------------
# STYLE CSS
# ---------------------------------------------------
st.markdown("""
<style>
:root {
    --bg: #f5f2e8;
    --ink: #1f2a22;
    --muted: #5a665f;
    --green: #0b4d33;
    --green-2: #13795b;
    --ochre: #d9a441;
    --clay: #a8402e;
    --gold: #e8b94a;
    --card: rgba(255, 255, 255, 0.72);
    --border: rgba(31, 42, 34, 0.08);
    --shadow: 0 16px 38px rgba(31, 42, 34, 0.12);
}

.stApp {
    background:
        radial-gradient(circle at 12% 15%, rgba(11,77,51,0.10) 0%, transparent 30%),
        radial-gradient(circle at 88% 8%, rgba(216,164,65,0.14) 0%, transparent 28%),
        radial-gradient(circle at 75% 80%, rgba(168,64,46,0.10) 0%, transparent 30%),
        linear-gradient(180deg, #fbfcfb 0%, #eef3ee 100%);
    color: var(--ink);
}

.block-container {
    padding-top: 1.8rem;
    max-width: 1120px;
}

.hero-band {
    background: linear-gradient(135deg, rgba(11,77,51,0.98), rgba(8,33,22,0.95));
    border-radius: 24px;
    padding: 42px 28px;
    text-align: center;
    box-shadow: 0 22px 50px rgba(8,33,22,0.22);
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}

.hero-band::before {
    content: "";
    position: absolute;
    top: -50px;
    right: -40px;
    width: 220px;
    height: 220px;
    background: radial-gradient(circle, rgba(232,185,74,0.35), transparent 70%);
    border-radius: 50%;
}

.hero-band::after {
    content: "";
    position: absolute;
    bottom: -60px;
    left: -40px;
    width: 200px;
    height: 200px;
    background: radial-gradient(circle, rgba(255,255,255,0.08), transparent 70%);
    border-radius: 50%;
}

.hero-band h1 {
    color: #f8edd1 !important;
    font-size: 44px;
    font-weight: 900;
    position: relative;
    z-index: 1;
    margin-bottom: 4px;
}

.hero-band h4 {
    color: #f0d68a;
    font-weight: 600;
    letter-spacing: 1.2px;
    position: relative;
    z-index: 1;
}

.hero-band p {
    color: rgba(255,255,255,0.86);
    font-size: 16px;
    position: relative;
    z-index: 1;
}

h3, .stSubheader {
    color: var(--green);
    font-weight: 800;
}

div[data-testid="metric-container"] {
    background: var(--card);
    backdrop-filter: blur(12px);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 18px 16px;
    box-shadow: var(--shadow);
}

div[data-testid="column"]:nth-child(1) div[data-testid="metric-container"] {
    border-top: 4px solid var(--green);
}
div[data-testid="column"]:nth-child(2) div[data-testid="metric-container"] {
    border-top: 4px solid var(--ochre);
}
div[data-testid="column"]:nth-child(3) div[data-testid="metric-container"] {
    border-top: 4px solid var(--clay);
}

[data-testid="stDataFrame"] {
    border-radius: 16px;
    overflow: hidden;
    box-shadow: var(--shadow);
}

div[data-testid="stAlert"] {
    background: var(--card) !important;
    backdrop-filter: blur(10px);
    border-radius: 16px;
    border-left: 5px solid var(--green);
    box-shadow: var(--shadow);
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0b4d33 0%, #08381f 100%);
}

section[data-testid="stSidebar"] * {
    color: #fbf6ea;
}

hr {
    border-color: rgba(11,77,51,0.14) !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# PALETTE PLOTLY
# ---------------------------------------------------
PALETTE = ["#0B4D33", "#D9A441", "#A8402E", "#4A8F6B", "#E8B94A", "#7A2E22", "#2E7D5B", "#C98A2E"]

def style_fig(fig, title):
    fig.update_layout(
        template="plotly_white",
        title=dict(
            text=title,
            x=0.5,
            font=dict(size=18, color="#0B4D33")
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,253,246,0.45)",
        font=dict(color="#1F2A22"),
        colorway=PALETTE,
        height=520,
        margin=dict(t=70, l=30, r=30, b=30)
    )
    fig.update_xaxes(title_text="")
    fig.update_yaxes(title_text="")
    return fig

# ---------------------------------------------------
# CHARGEMENT DES DONNÉES
# ---------------------------------------------------
try:
    df = pd.read_csv("data/raw/scolaires.csv")

    # ---------------------------------------------------
    # BANDEAU D'ACCUEIL
    # ---------------------------------------------------
    st.markdown("""
    <div class="hero-band">
        <h1>EduData Togo</h1>
        <h4>Data Challenge Education 2026</h4>
        <p>Analyse des établissements scolaires du Togo pour une éducation plus équitable.</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------------------------------------------
    # KPI
    # ---------------------------------------------------
    nb_etablissements = len(df)
    nb_regions = df["region_nom_bdd"].nunique()
    nb_categories = df["etablissement_categorie"].nunique()

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Établissements", f"{nb_etablissements:,}")
    with col2:
        st.metric("Régions", nb_regions)
    with col3:
        st.metric("Catégories", nb_categories)

    st.divider()

    # ---------------------------------------------------
    # GRAPHIQUE PAR RÉGION
    # ---------------------------------------------------
    st.subheader("Répartition des établissements par région")

    region_count = (
        df["region_nom_bdd"]
        .value_counts()
        .reset_index()
    )
    region_count.columns = ["Région", "Nombre"]

    fig_region = px.bar(
        region_count,
        x="Région",
        y="Nombre",
        text="Nombre",
        color="Région",
        color_discrete_sequence=PALETTE
    )
    fig_region.update_traces(textposition="outside", cliponaxis=False)
    fig_region = style_fig(fig_region, "Nombre d'établissements scolaires par région")
    st.plotly_chart(fig_region, use_container_width=True)

    st.divider()

    # ---------------------------------------------------
    # GRAPHIQUE DES CATÉGORIES
    # ---------------------------------------------------
    st.subheader("Catégories des établissements")

    categorie = (
        df["etablissement_categorie"]
        .astype(str)
        .value_counts()
        .reset_index()
    )
    categorie.columns = ["Catégorie", "Nombre"]

    fig_pie = px.pie(
        categorie,
        values="Nombre",
        names="Catégorie",
        hole=0.45,
        color_discrete_sequence=PALETTE
    )
    fig_pie.update_traces(textposition="inside", textinfo="percent+label")
    fig_pie = style_fig(fig_pie, "Répartition des catégories d'établissements")
    st.plotly_chart(fig_pie, use_container_width=True)

    st.divider()

    # ---------------------------------------------------
    # TABLEAU DES RÉGIONS
    # ---------------------------------------------------
    st.subheader("Répartition détaillée des régions")
    st.dataframe(region_count, use_container_width=True)

    st.divider()

    # ---------------------------------------------------
    # APERÇU DES DONNÉES
    # ---------------------------------------------------
    st.subheader("Aperçu des données")
    st.dataframe(df.head(10), use_container_width=True)

    st.divider()

    # ---------------------------------------------------
    # ANALYSE DES DONNÉES
    # ---------------------------------------------------
    st.subheader("Analyse des données")
    st.success(f"""
Le Togo compte actuellement **{nb_etablissements:,} établissements scolaires**
recensés dans cette base de données.

Les établissements sont répartis dans **{nb_regions} régions administratives**
et se déclinent en plusieurs catégories.

Cette analyse constitue une première étape essentielle pour identifier les disparités
territoriales et orienter les investissements vers les zones les plus prioritaires.
""")

    st.subheader("Recommandation")
    st.info("""
Il est recommandé de poursuivre l'analyse des infrastructures scolaires,
des enseignants et des résultats académiques afin de disposer d'une vision
complète des besoins du système éducatif togolais.
""")

except FileNotFoundError:
    st.error("Le fichier scolaires.csv est introuvable dans le dossier data/raw.")
except Exception as e:
    st.error(f"Une erreur est survenue : {e}")