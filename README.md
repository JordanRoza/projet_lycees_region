# Projet lycees regions
```
Compare les indicateurs de résultats et les IPS des lycés des hautes de france au bac 2025.
```
## Les données	
```
Sur chaque fichier, une ligne représente un établissement
Source (DEPP, data.education.gouv.fr), la licence (Licence Ouverte 2.0), 
Copier les 2 fichiers dans le dossier data.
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
```