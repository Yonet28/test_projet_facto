import random
import pandas as pd
import numpy as np
from config import *

def creer_donnees():
    dates = pd.date_range(start="2023-01-01", periods=JOURS_SIMULATION)
    # Simulation de prix aléatoires
    prix = np.random.randint(MIN_VAL, MAX_VAL, size=(JOURS_SIMULATION))
    
    df = pd.DataFrame({"Date": dates, "Prix": prix})
    
    # On sauve en CSV
    df.to_csv(FICHIER_DONNEES, index=False)
    print(f"Données générées : {len(df)} lignes.")
    return df

# Code exécuté directement (mauvaise pratique que l'IA doit corriger)
if __name__ != "__main__":
    print("Attention, generate_data est importé !")