# Analyse de la gravité des accidents de la route

## Auteurs
DELAVAULT Adrien, BERNAGE Jules — TD6.

## Prérequis
Onyxia (SSP Cloud), service Jupyter-PySpark, accès S3 configuré, Python, s3fs et DuckDB (installé dans le notebook). Exécution observée : Spark 4.3.0 en mode local[*], DuckDB 2.0.1.

## Jeu de données
Tarikwa Tesfa Bedane, *Road Traffic Accident Dataset of Addis Ababa City*, V2 (2024). [Source](https://data.mendeley.com/datasets/xytv86278f/2), DOI 10.17632/xytv86278f.2, licence CC BY 4.0. Fichier brut `RTA Dataset.csv`, téléchargé le 29/11/2026 : 4 302 433 octets, 12 316 lignes, 32 variables.

## Problématique
Quels facteurs temporels, environnementaux et routiers sont associés à la gravité des accidents enregistrés à Addis-Abeba ? La proportion de blessures graves ou mortelles est comparée par catégorie.

## Stockage S3
Bucket d'origine : `adriendlvt`. Préfixes : `bigdata_project/raw/RTA Dataset.csv`, `bigdata_project/processed/accidents_clean/`, `bigdata_project/processed/severity_analysis/`.

## Reproduction
1. Télécharger le CSV brut (pas `cleaned.csv`), puis le déposer dans le préfixe raw de son bucket via Data Storage.
2. Lancer Jupyter-PySpark avec la configuration S3 par défaut, importer `src/bigdata_pipeline.ipynb` et ouvrir un kernel Python.
3. Exécuter les cellules dans l'ordre (Shift+Entrée), renseigner le bucket si demandé et installer DuckDB via la cellule prévue. Si nécessaire redémarrer le kernel puis relancer toutes les cellules.
4. Contrôler 12 316 lignes, 1 901 accidents graves ou mortels et 59 lignes analytiques. Les écritures en mode overwrite remplacent uniquement les résultats traités. Le benchmark local nécessite Spark en mode local.
5. Pour reproduire les graphiques depuis les résultats archivés : `python -m pip install matplotlib` puis `python src/graphiques.py` depuis la racine du dépôt.

Les captures originales du 29/11/2026 sont dans `evidence/`. Les résultats agrégés archivés sont dans `figures/`. Le notebook public a été nettoyé de ses sorties et rendu configurable après l'exécution initiale ; cette adaptation n'a pas été réexécutée sur Onyxia.
