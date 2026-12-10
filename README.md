# Projet lycees regions
```
Compare les indicateurs de résultats et les IPS des lycés généraux et technologiques des hautes de france au bac 2025.
Comparaison lycés publics vs privés sous contrats.
Valeures de comparaison: taux de mentions moyen, IPS moyen, valeur ajouté

```
## Les données	
```
Sur chaque fichier, une ligne représente un établissement
Source (DEPP, data.education.gouv.fr), la licence (Licence Ouverte 2.0), 
Copier les 2 fichiers dans le dossier data.
Les graphiques sont enregistrés dans le dossier figures
```
## Installer	
```
Dans C/projet créer le dossier projet_lycees_region
Créer l'environnement virtuel avec uv venv
Activer l'environnement virtuel avec: .venv\Scripts\activate
installer Pandas en utilisant requirements.txt : uv pip install -r requirements.txt
```
## Lancer	
```
lire le main avec uv run python main.py
la sortie attendue est des lignes de textes répondant aux questions:
- comparer les 2 dataset
- de quels lycées parle-t-on ?
- comparaison par tranches d'IPS
- 1 graphique nuage de points sur le taux de mentions par IPS
- 1 graphique en barre sur le taux de mentions par tranches IPS
```
## Résultats

* **Fichier des résultats :** 199 lycées généraux et technologiques.
* **Fichier des IPS :** 348 lycées répartis ainsi :
  * **LEGT :** 143 lycées
  * **LP :** 136 lycées
  * **LPO :** 69 lycées

> *Note méthodologique : Nous travaillons uniquement sur les lycées généraux et technologiques. Les 14 lycés qui n'ont pas de valeur ajoutée connue sont écartés de cette analyse.*

**Échantillon retenu :** 185 lycées généraux et technologiques (61 privés sous contrat, 124 publics).

---

## Résultats globaux

* **Lycées privés sous contrat :** taux de mentions moyen de **72,8 %** (IPS moyen de **126,3**).
* **Lycées publics :** taux de mentions moyen de **55,8 %** (IPS moyen de **104,0**).

---

## Analyse par tranche d'IPS et par secteur

### Moyenne de mentions (en %)

| Tranche d'IPS | Privé sous contrat | Public |
| :--- | :---: | :---: |
| **Moins de 110** | 52,7 % | 52,5 % |
| **110 à 125** | 67,5 % | 64,8 % |
| **125 à 140** | 75,8 % | 75,2 % |
| **Plus de 140** | 90,4 % | *N/A* |

### Nombre de lycées

| Tranche d'IPS | Privé sous contrat | Public |
| :--- | :---: | :---: |
| **Moins de 110** | 9 | 94 |
| **110 à 125** | 13 | 26 |
| **125 à 140** | 30 | 4 |
| **Plus de 140** | 9 | 0 |

---

## Graphiques
![nuage-ips-mentions](figures/nuage-ips-mentions.png)
![tranches-ips](figures/tranches-ips.png)

## Conclusion

À tranche d'IPS comparable, on observe un taux de mentions très légèrement supérieur pour les lycées privés :
* **+2,7 points** sur la tranche 110 à 125 ;
* **+0,5 point** sur la tranche 125 à 140.
