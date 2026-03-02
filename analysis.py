import pandas as pd
from config import FICHIER_DONNEES

def calculer_moyenne_mobile():
    try:
        df = pd.read_csv(FICHIER_DONNEES)
        # Calcul d'une moyenne mobile sur 7 jours
        df['Moyenne_7J'] = df['Prix'].rolling(window=7).mean()
        return df
    except FileNotFoundError:
        print("Erreur : Fichier non trouvé. Lancez la génération d'abord.")
        return None

def obtenir_statistiques(df):
    return {
        "max": df['Prix'].max(),
        "min": df['Prix'].min(),
        "mean": df['Prix'].mean()
    }