import streamlit as st
import pandas as pd

# Chargement du fichier
try:
    df = pd.read_csv("data/raw/etablissements-scolaires-professeurs.csv")

    # Titre
    st.title("Enseignants")

    st.write("""
    Cette section permet d’analyser les caractéristiques des enseignants
    recensés au Togo afin d’identifier leurs profils, leurs qualifications
    et leurs besoins.
    """)

    # Afficher toutes les colonnes
    st.subheader("Colonnes détectées dans le fichier CSV")
    st.write(df.columns.tolist())

    # Afficher la taille du fichier
    st.subheader("Informations générales")
    st.write(f"Nombre de lignes : {df.shape[0]}")
    st.write(f"Nombre de colonnes : {df.shape[1]}")

    # Afficher les premières lignes
    st.subheader("Aperçu des données")
    st.dataframe(df.head(10), use_container_width=True)

    # Vérifier si la colonne existe
    if "region_nom_bdd" in df.columns:

        st.success(
            "La colonne 'region_nom_bdd' existe dans le fichier."
        )

        nb_regions = df["region_nom_bdd"].nunique()

        st.metric(
            "Nombre de régions",
            nb_regions
        )

    else:

        st.error(
            "La colonne 'region_nom_bdd' est introuvable."
        )

        st.warning("""
Vérifiez que :

- vous utilisez le bon fichier CSV ;
- le séparateur est correct ;
- les données des enseignants ont bien été téléchargées ;
- le nom des colonnes correspond à celui utilisé dans le code.
        """)


except FileNotFoundError:

    st.error(
        "Le fichier professeurs.csv est introuvable dans data/raw."
    )

except Exception as e:

    st.error(
        f"Une erreur est survenue : {e}"
    )