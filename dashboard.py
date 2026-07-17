import streamlit as st
from src.theme import load_theme

st.set_page_config(
    page_title="EduData Togo",
    page_icon="",
    layout="wide"
)
load_theme

st.markdown("""
<style>
:root {
    --bg: #f5f2e8;
    --ink: #1f2a22;
    --muted: #5a665f;
    --green: #0b4d33;
    --gold: #d9a441;
}

.stApp {
    background:
        radial-gradient(circle at 12% 15%, rgba(11,77,51,0.10) 0%, transparent 28%),
        radial-gradient(circle at 88% 8%, rgba(216,164,65,0.14) 0%, transparent 26%),
        linear-gradient(180deg, #fbfcfb 0%, #eef3ee 100%);
    color: var(--ink);
}

.block-container {
    padding-top: 1.6rem;
    max-width: 980px;
}

.hero {
    background: linear-gradient(135deg, rgba(11,77,51,0.98), rgba(8,33,22,0.95));
    border-radius: 24px;
    padding: 42px 28px;
    text-align: center;
    box-shadow: 0 22px 50px rgba(8,33,22,0.22);
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}

.hero::before {
    content: "";
    position: absolute;
    top: -50px;
    right: -40px;
    width: 220px;
    height: 220px;
    background: radial-gradient(circle, rgba(232,185,74,0.32), transparent 70%);
    border-radius: 50%;
}

.hero h1 {
    margin: 0;
    font-size: clamp(38px, 5vw, 58px);
    font-weight: 900;
    color: #f8edd1;
    position: relative;
    z-index: 1;
}

.hero .tag {
    margin-top: 10px;
    color: #f0d68a;
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    position: relative;
    z-index: 1;
}

.hero .desc {
    margin-top: 14px;
    color: rgba(255,255,255,0.86);
    font-size: 16px;
    line-height: 1.8;
    position: relative;
    z-index: 1;
}

.card {
    background: rgba(255,255,255,0.74);
    border: 1px solid rgba(31,42,34,0.08);
    border-radius: 20px;
    padding: 26px 28px;
    box-shadow: 0 14px 34px rgba(31,42,34,0.10);
    margin-top: 18px;
}

.card h3 {
    margin-top: 0;
    color: var(--green);
    font-weight: 850;
}

.card ul {
    margin-bottom: 0;
    padding-left: 20px;
}

.card li {
    margin-bottom: 8px;
    line-height: 1.7;
}

.section-label {
    display: inline-block;
    margin-bottom: 10px;
    padding: 6px 12px;
    border-radius: 999px;
    background: rgba(11,77,51,0.08);
    color: var(--green);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.6px;
    text-transform: uppercase;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>EduData Togo</h1>
    <div class="tag">Data Challenge Education 2026</div>
    <div class="desc">
        Analyse des inégalités éducatives au Togo à partir des données ouvertes.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-label">Objectifs</div>', unsafe_allow_html=True)

st.markdown("""
<div class="card">
    <h3>Ce que cette plateforme permet</h3>
    <ul>
        <li>Identifier les disparités territoriales.</li>
        <li>Analyser les infrastructures scolaires.</li>
        <li>Évaluer la capacité enseignante.</li>
        <li>Étudier les résultats scolaires.</li>
        <li>Proposer des recommandations.</li>
    </ul>
</div>
""", unsafe_allow_html=True)