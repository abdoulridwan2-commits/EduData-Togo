import streamlit as st
import pandas as pd

df = pd.read_csv("data/raw/professeurs.csv")

st.title("Exploration des données")

st.write(df.columns.tolist())

st.dataframe(df.head())