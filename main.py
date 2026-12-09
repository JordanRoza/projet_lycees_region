import pandas as pd

resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";"
)
# ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";")

print(resultats["libelle_region"])
