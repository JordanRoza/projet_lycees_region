import pandas as pd

# initialiser les df
resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";"
)
ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";")
resultats_ips = pd.merge(resultats, ips[["uai", "ips_voie_gt"]], on="uai")

# comparer les 2 dataset
resultats_hdf = resultats[
    (resultats["libelle_region"] == "HAUTS-DE-FRANCE") & (resultats["annee"] == 2025)
]

ips_hdf = ips[
    (ips["region_academique"] == "HAUTS-DE-FRANCE")
    & (ips["rentree_scolaire"] == "2024-2025")
]
print(
    f"Le fichier des résultats contient {len(resultats_hdf)} lycés généraux et technologiques dans les hauts de france au bac 2025"
)
print(
    f"Le fichier des ips contient {len(ips_hdf)} lycés dans les hauts de france au bac 2025"
)
for nom, valeur in (ips_hdf.groupby("type_de_lycee").size()).items():
    print(f"{nom} :  {valeur} lycés")

# de quels lycées parle-t-on ?

colonnes = ["uai", "secteur", "taux_men_total", "va_men_total", "ips_voie_gt"]
donnees_hdf = resultats_ips[resultats_ips["libelle_region"] == "HAUTS-DE-FRANCE"]
donnees_hdf = donnees_hdf[donnees_hdf["annee"] == 2025]
donnees_hdf = donnees_hdf[colonnes]

print(
    f"Les {len(donnees_hdf)} lycées généraux et technologiques des hauts de france, bac 2025 : {donnees_hdf['secteur'].value_counts()['privé sous contrat']} privés sous contrat, {donnees_hdf['secteur'].value_counts()['public']} publics"
)

# mieux en quoi ?
#  taux de mentions ou valeur ajoutée (écart entre le résultat observé et le résultat attendu compte tenu des élèves accueillis)
# L'exemple suit le taux de mentions

# Moyenne mentions par secteur:
print(donnees_hdf)
moy_mentions = round((donnees_hdf.groupby("secteur")["taux_men_total"].mean()), 1)
print(
    f"le taux de mentions moyen est de {moy_mentions['privé sous contrat']} % dans les lycées privés sous contrat et de {moy_mentions['public']} % dans les lycées publics"
)

# Moyenne IPS par secteur:
moy_ips = round((donnees_hdf.groupby("secteur")["ips_voie_gt"].mean()), 1)
print(moy_ips)

# Moyenne va par secteur:
moy_va = round((donnees_hdf.groupby("secteur")["va_men_total"].mean()), 1)
print(moy_va)


# print(resultats_ips.iloc[0])
# print(resultats["libelle_region"].unique())
# print(ips["region_academique"].unique())


# mieux en quoi ?
# à élèves comparables ?

# 7. Restitution
# Une seule phrase, avec la population, l'année et l'unité
# Le taux de mentions et l'IPS dans la même phrase
# L'écart à IPS comparable et la valeur ajoutée moyenne, pas "font mieux"
# Les petits effectifs signalés

# Au bac 2025, dans les 69 lycées généraux et technologiques du Rhône, le taux de mentions moyen est de 72.8 % dans les lycées privés sous contrat et de 54.1 % dans les lycées publics ; à IPS comparable (110 à 140), l'écart entre les deux secteurs est de moins de 5 points ; la valeur ajoutée moyenne est négative dans les deux secteurs (-4.2 et -5.5 points).
