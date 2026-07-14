import pandas as pd

# Charger le fichier
df = pd.read_excel("data/raw/nom_du_fichier.xlsx")

# Afficher les 5 premières lignes
print(df.head())

# Afficher les informations générales
print(df.info())

# Afficher le nombre de lignes et de colonnes
print(df.shape)

# Afficher les noms des colonnes
print(df.columns)