import matplotlib.pyplot as plt
import pandas as pd

# initialiser les df
resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";"
)
ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";")

# comparer les 2 dataset
resultats_hdf = resultats[
    (resultats["libelle_region"] == "HAUTS-DE-FRANCE") & (resultats["annee"] == 2025)
]

ips_hdf = ips[
    (ips["region_academique"] == "HAUTS-DE-FRANCE")
    & (ips["rentree_scolaire"] == "2024-2025")
]
print(
    f"\n\nLe fichier des résultats contient {len(resultats_hdf)} lycés généraux et technologiques dans les hauts de france au bac 2025"
)
print(
    f"Le fichier des ips contient {len(ips_hdf)} lycés dans les hauts de france au bac 2025"
)
for nom, valeur in (ips_hdf.groupby("type_de_lycee").size()).items():
    print(f"{nom} :  {valeur} lycés")

# de quels lycées parle-t-on ?

donnees_hdf = pd.merge(resultats_hdf, ips_hdf[["uai", "ips_voie_gt"]], on="uai")

colonnes = ["uai", "secteur", "taux_men_total", "va_men_total", "ips_voie_gt"]
donnees_hdf = donnees_hdf[colonnes]
donnees_hdf = donnees_hdf.dropna(subset=["va_men_total"])

print(
    f"Les {len(donnees_hdf)} lycées généraux et technologiques des hauts de france, bac 2025 : {donnees_hdf['secteur'].value_counts()['privé sous contrat']} privés sous contrat, {donnees_hdf['secteur'].value_counts()['public']} publics"
)


# mieux en quoi ?
#  taux de mentions ou valeur ajoutée (écart entre le résultat observé et le résultat attendu compte tenu des élèves accueillis)
# L'exemple suit le taux de mentions

# Moyenne mentions par secteur:
moy_mentions = round((donnees_hdf.groupby("secteur")["taux_men_total"].mean()), 1)
# Moyenne IPS par secteur:
moy_ips = round((donnees_hdf.groupby("secteur")["ips_voie_gt"].mean()), 1)
# Moyenne va par secteur:
moy_va = round((donnees_hdf.groupby("secteur")["va_men_total"].mean()), 1)

print(
    f"le taux de mentions moyen est de {moy_mentions['privé sous contrat']} % dans les lycées privés sous contrat pour un IPS moyen de {moy_ips['privé sous contrat']} et de {moy_mentions['public']} % dans les lycées publics pour un IPS moyen de {moy_ips['public']}"
)

# Graphique nuage
lycées_publics = donnees_hdf[donnees_hdf["secteur"] == "public"]
lycées_prives = donnees_hdf[donnees_hdf["secteur"] == "privé sous contrat"]
print(lycées_publics.iloc[0])
moy_ips_public = round((lycées_publics["ips_voie_gt"].mean()), 1)
moy_ips_prives = round((lycées_prives["ips_voie_gt"].mean()), 1)
print(moy_ips_public)
print(moy_ips_prives)

plt.scatter(
    lycées_publics["ips_voie_gt"],
    lycées_publics["taux_men_total"],
    color="blue",
    label="Public",
)
plt.scatter(
    lycées_prives["ips_voie_gt"],
    lycées_prives["taux_men_total"],
    color="red",
    label="privé sous contrat",
)

plt.axvline(moy_ips_public)
plt.axvline(moy_ips_prives)

plt.title("taux de mentions par IPS")
plt.xlabel("IPS de la voie générale et technologique")
plt.ylabel("taux de mentions, en %")
plt.legend()
plt.savefig("figures/nuage-ips-mentions.png")
plt.show()

# Graphique histogramme avec groupe
bornes = [0, 110, 125, 140, 200]
noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]
couleurs = {"public": "blue", "privé sous contrat": "red"}
donnees_hdf["tranche"] = pd.cut(donnees_hdf["ips_voie_gt"], bins=bornes, labels=noms)

moyennes = donnees_hdf.groupby(["tranche", "secteur"], observed=False)[
    "taux_men_total"
].mean()
tableau = moyennes.unstack()
print(tableau.round(1))
print(donnees_hdf.groupby(["tranche", "secteur"], observed=False).size().unstack())

tableau.plot(kind="bar", color=couleurs)
plt.xlabel("Tranche d'IPS")
plt.ylabel("Taux de mentions moyen, en %")
plt.title("Taux de mentions moyen par tranche d'IPS")
plt.xticks(rotation=0)
plt.savefig("figures/tranches-ips.png")
plt.show()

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

# plt.scatter
