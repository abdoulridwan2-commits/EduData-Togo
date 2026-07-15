import streamlit as st

st.set_page_config(
    page_title="EduData Togo",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
:root {
    --bg: #f4f7f5;
    --ink: #10251d;
    --muted: #5f6f67;
    --green: #0b4d33;
    --green-2: #13795b;
    --gold: #d9a441;
    --card: rgba(255,255,255,0.78);
    --border: rgba(16,37,29,0.08);
    --shadow: 0 14px 40px rgba(16,37,29,0.10);
}

.stApp {
    background:
        radial-gradient(circle at top left, rgba(11,77,51,0.08), transparent 28%),
        radial-gradient(circle at top right, rgba(217,164,65,0.10), transparent 25%),
        linear-gradient(180deg, #fbfcfb 0%, #eef3ef 100%);
    color: var(--ink);
}

.block-container {
    max-width: 1100px;
    padding-top: 1.8rem;
    padding-bottom: 2.5rem;
}

.hero {
    background: linear-gradient(135deg, rgba(11,77,51,0.98), rgba(8,33,22,0.96));
    border-radius: 24px;
    padding: 40px 28px;
    text-align: center;
    box-shadow: 0 22px 50px rgba(8,33,22,0.24);
    margin-bottom: 24px;
}

.title {
    font-size: clamp(38px, 5vw, 56px);
    font-weight: 900;
    margin: 0;
    color: #f6e7b8;
    letter-spacing: 0.5px;
}

.subtitle {
    margin-top: 10px;
    font-size: 14px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: rgba(255,255,255,0.75);
}

.section-label {
    display: inline-block;
    margin: 20px 0 10px;
    padding: 7px 12px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.8px;
    text-transform: uppercase;
    color: var(--green);
    background: rgba(11,77,51,0.08);
}

.fiche {
    background: var(--card);
    backdrop-filter: blur(12px);
    border: 1px solid var(--border);
    border-radius: 22px;
    padding: 28px 30px;
    margin: 18px 0;
    box-shadow: var(--shadow);
    transition: transform .22s ease, box-shadow .22s ease;
}

.fiche:hover {
    transform: translateY(-4px);
    box-shadow: 0 18px 46px rgba(16,37,29,0.14);
}

.fiche-green { border-top: 4px solid var(--green); }
.fiche-ochre { border-top: 4px solid var(--gold); }
.fiche-clay  { border-top: 4px solid #a8402e; }

.fiche-tab {
    display: inline-block;
    padding: 5px 11px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    margin-bottom: 12px;
    color: white;
}

.fiche-green .fiche-tab { background: var(--green); }
.fiche-ochre .fiche-tab { background: var(--gold); color: #203226; }
.fiche-clay .fiche-tab { background: #a8402e; }

.fiche h2 {
    margin: 4px 0 12px;
    font-size: 25px;
    font-weight: 850;
    color: var(--green);
}

.fiche p, .fiche li {
    font-size: 16px;
    line-height: 1.8;
    color: var(--ink);
}

.fiche ul {
    padding-left: 20px;
    margin-bottom: 0;
}

.fiche li {
    margin-bottom: 8px;
}

[data-testid="metric-container"] {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 18px;
    box-shadow: var(--shadow);
    padding: 18px 16px;
}

[data-testid="stMetricLabel"] {
    color: var(--muted);
    font-size: 13px;
    font-weight: 700;
}

[data-testid="stMetricValue"] {
    color: var(--ink);
    font-size: 28px;
    font-weight: 900;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="title">EduData Togo</div>
    <div class="subtitle">Analyse des données éducatives du Togo</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="fiche fiche-green">
<span class="fiche-tab">Fiche n°01</span>
<h2>Présentation du projet</h2>
<p><b>EduData Togo</b> est une plateforme interactive qui permet d’explorer et de visualiser les données du système éducatif togolais.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="fiche fiche-ochre">
<span class="fiche-tab">Fiche n°02</span>
<h2>Objectifs</h2>
<ul>
<li>Analyser les indicateurs éducatifs du Togo.</li>
<li>Étudier la répartition des établissements scolaires.</li>
<li>Identifier les différences entre les régions.</li>
<li>Faciliter la prise de décision grâce aux données.</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="fiche fiche-clay">
<span class="fiche-tab">Fiche n°03</span>
<h2>Technologies utilisées</h2>
<ul>
<li>Python</li>
<li>Streamlit</li>
<li>Pandas</li>
<li>Plotly</li>
<li>Folium</li>
<li>Intelligence artificielle</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown('<span class="section-label">Aperçu rapide</span>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Pays", "Togo")
with col2:
    st.metric("Secteur", "Éducation")
with col3:
    st.metric("Développement", "Python")

st.success("EduData Togo : la donnée au service d’une meilleure compréhension de l’éducation.")