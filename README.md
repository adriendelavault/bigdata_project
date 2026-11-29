# Analyse de la gravité des accidents de la route

## Auteurs
- DELAVAULT Adrien
- BERNAGE Jules

**Groupe : TD6**

## Prérequis
- Plateforme Onyxia (SSP Cloud).
- Jupyter-PySpark et Python.
- Stockage objet S3.
- Bibliothèques PySpark, s3fs et DuckDB.

## Jeu de données
- **Nom :** Road Traffic Accident Dataset of Addis Ababa City.
- **Source :** https://data.mendeley.com/datasets/xytv86278f/2
- **Licence :** CC BY 4.0.
- **Date de téléchargement :** 29/11/2026.
- **Taille :** 4 302 433 octets (4,30 Mo).
- **Dimensions :** 12 316 observations et 32 variables.

## Problématique
Quels facteurs environnementaux, temporels et routiers sont associés à la gravité des accidents de la route à Addis-Abeba ? L'objectif est d'identifier les catégories présentant les proportions les plus élevées d'accidents graves ou mortels.

## Stockage S3
Bucket : `adriendlvt`

- Données brutes : `bigdata_project/raw/RTA Dataset.csv`
- Données nettoyées : `bigdata_project/processed/accidents_clean/`
- Résultats analytiques : `bigdata_project/processed/severity_analysis/`

## Reproduction du projet
1. Télécharger le fichier CSV brut depuis la source indiquée.
2. Importer le fichier dans le dossier `bigdata_project/raw/` de son bucket S3.
3. Lancer le service Jupyter-PySpark sur Onyxia avec la configuration S3 par défaut.
4. Importer le notebook `src/bigdata_pipeline.ipynb` dans JupyterLab.
5. Adapter la variable `bucket` dans la deuxième cellule.
6. Exécuter toutes les cellules dans l'ordre.
7. Vérifier les résultats : 12 316 accidents, dont 1 901 graves ou mortels, et 59 lignes analytiques.

Pour relancer le pipeline, sélectionner **Kernel > Restart Kernel and Run All Cells**. Les données traitées sont remplacées sans modifier les données brutes.

Les preuves d'exécution sont disponibles dans le dossier `evidence/`.
