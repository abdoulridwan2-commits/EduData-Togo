import streamlit as st

st.set_page_config(
    page_title="EduData Togo",
    page_icon="",
    layout="wide"
)

# ================= STYLE =================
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
    max-width: 980px;
}

/* ===== Bandeau titre en verre dépoli ===== */
.chalk-band {
    background: linear-gradient(135deg, rgba(11,77,51,0.92) 0%, rgba(5,38,23,0.95) 100%);
    backdrop-filter: blur(6px);
    border: 1px solid rgba(232,185,74,0.25);
    border-radius: 18px;
    padding: 46px 20px 40px;
    text-align: center;
    box-shadow: 0 20px 50px rgba(5,38,23,0.35);
    margin-bottom: 10px;
    position: relative;
    overflow: hidden;
}
.chalk-band::after {
    content: "";
    position: absolute;
    top: -50%; right: -15%;
    width: 260px; height: 260px;
    background: radial-gradient(circle, rgba(232,185,74,0.4), transparent 70%);
    border-radius: 50%;
}
.title {
    font-weight: 900;
    font-size: 50px;
    background: linear-gradient(90deg, #FBF6EA, #F0D68A);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    position: relative;
    z-index: 1;
    letter-spacing: 0.5px;
}
.subtitle {
    text-align: center;
    font-size: 15px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--ink-soft);
    margin: 20px 0 44px;
    font-weight: 600;
}

/* ===== Fiches en verre dépoli ===== */
.fiche {
    background: var(--card-bg);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.5);
    padding: 30px 34px;
    border-radius: 16px;
    margin: 24px 0;
    position: relative;
    box-shadow: 0 14px 34px rgba(31,42,34,0.12);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.fiche:hover {
    transform: translateY(-5px);
    box-shadow: 0 20px 42px rgba(31,42,34,0.18);
}
.fiche-green { border-top: 4px solid var(--green); }
.fiche-ochre { border-top: 4px solid var(--ochre); }
.fiche-clay  { border-top: 4px solid var(--clay); }

.fiche-tab {
    display: inline-block;
    color: #FBF6EA;
    font-size: 11px;
    letter-spacing: 1px;
    padding: 4px 10px;
    border-radius: 20px;
    margin-bottom: 12px;
    font-weight: 600;
}
.fiche-green .fiche-tab { background: var(--green); }
.fiche-ochre .fiche-tab { background: var(--ochre); color: #1F2A22; }
.fiche-clay  .fiche-tab { background: var(--clay); }

.fiche h2 {
    color: var(--green);
    font-size: 26px;
    margin: 4px 0 14px;
    font-weight: 800;
}
.fiche p, .fiche li {
    color: var(--ink);
    font-size: 16.5px;
    line-height: 1.75;
}

.section-label {
    font-size: 13px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--clay);
    display: block;
    margin: 44px 0 4px;
    font-weight: 700;
}

/* ===== Metrics en verre dépoli ===== */
[data-testid="metric-container"] {
    background: var(--card-bg);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.5);
    padding: 18px 20px;
    border-radius: 12px;
    box-shadow: 0 10px 24px rgba(31,42,34,0.10);
}
div[data-testid="column"]:nth-child(1) [data-testid="metric-container"] { border-top: 3px solid var(--green); }
div[data-testid="column"]:nth-child(2) [data-testid="metric-container"] { border-top: 3px solid var(--ochre); }
div[data-testid="column"]:nth-child(3) [data-testid="metric-container"] { border-top: 3px solid var(--clay); }
</style>
""", unsafe_allow_html=True)

# ================= CONTENU =================
st.markdown("""
<div class="chalk-band">
    <div class="title"> EduData Togo</div>
</div>
<div class="subtitle">Analyse des données éducatives du Togo</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="fiche fiche-green">
<span class="fiche-tab">FICHE N°01</span>
<h2>Présentation du projet</h2>
<p>
<b>EduData Togo</b> est une plateforme interactive permettant
d'explorer et de visualiser les données du système éducatif togolais.
Le projet utilise la Data Science pour transformer les données
éducatives en informations simples grâce aux graphiques,
aux indicateurs statistiques et aux cartes interactives.
</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="fiche fiche-ochre">
<span class="fiche-tab">FICHE N°02</span>
<h2> Objectifs</h2>
<ul>
<li> Analyser les indicateurs éducatifs du Togo</li>
<li> Étudier la répartition des établissements scolaires</li>
<li> Identifier les différences entre les régions</li>
<li> Faciliter la prise de décision grâce aux données</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="fiche fiche-clay">
<span class="fiche-tab">FICHE N°03</span>
<h2> Technologies utilisées</h2>
<ul>
<li> Python</li>
<li> Streamlit</li>
<li> Pandas</li>
<li> Plotly</li>
<li> Folium</li>
<li> Intelligence Artificielle</li>
</ul>
</div>
""", unsafe_allow_html=True)

# ================= INDICATEURS =================
st.markdown('<span class="section-label"> Aperçu rapide</span>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(" Pays", "Togo")
with col2:
    st.metric(" Secteur", "Education")
with col3:
    st.metric(" Développement", "Python")

st.success(" EduData Togo : la donnée au service d'une meilleure compréhension de l'éducation.")