import time
import matplotlib.pyplot as plt
from generate_data import creer_donnees
import analysis
import config

print("--- Démarrage du Crypto Simulator ---")

# 1. Génération
print("Etape 1 : Création des data...")
df_raw = creer_donnees()
time.sleep(1)

# 2. Analyse
print("Etape 2 : Analyse...")
df_analyzed = analysis.calculer_moyenne_mobile()
stats = analysis.obtenir_statistiques(df_analyzed)

print(f"Statistiques pour {config.SYMBOLE} :")
print(stats)

# 3. Visualisation (Code qui devrait être dans un fichier séparé normalement)
print("Etape 3 : Graphique...")
plt.figure(figsize=(10, 6))
plt.plot(df_analyzed['Prix'], label='Prix Journalier', color='blue')
plt.plot(df_analyzed['Moyenne_7J'], label='Moyenne 7 jours', color='orange', linestyle='--')
plt.title(f"Évolution du {config.CRYPTO_NAME}")
plt.xlabel("Jours")
plt.ylabel("Prix ($)")
plt.legend()
plt.grid(True)
print("Graphique généré. Fermez la fenêtre pour finir.")
plt.show()

print("Fin du programme.")