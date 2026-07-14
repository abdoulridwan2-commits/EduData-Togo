import streamlit as st
from utils.data_loader import load_data
import plotly.express as px
# Charger les données
df = load_data("data/raw/scolaires.csv")

st.title("Établissements scolaires")

# Nombre total de lignes
st.metric(
    label="Nombre total d'établissements",
    value=len(df)
)

# Afficher les données
st.dataframe(df.head())
st.metric(
    "Nombre de lignes",
    len(df)
)

st.metric(
    "Nombre de colonnes",
    len(df.columns)
)


region_count = df["REGION"].value_counts()

fig = px.bar(
    x=region_count.index,
    y=region_count.values,
    labels={
        "x": "Région",
        "y": "Nombre d'établissements"
    },
    title="Répartition des établissements par région"
)

st.plotly_chart(fig, use_container_width=True)