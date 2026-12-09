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


# print(resultats_ips.iloc[0])
# print(resultats["libelle_region"].unique())
# print(ips["region_academique"].unique())


# mieux en quoi ?
# à élèves comparables ?
