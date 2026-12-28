# Parcours Data Engineering

Ce dépôt retrace mon autoformation au métier de **data engineer**, d'octobre 2026 à janvier 2027 : 2h30 par jour, 6 jours sur 7, uniquement avec des ressources gratuites.

Chaque semaine a son dossier, avec les exercices, les notes de cours et les réponses aux quiz. Les projets plus importants ont leur propre dépôt.

## Compétences travaillées

| Domaine | Outils et notions |
| --- | --- |
| Environnement | Linux (Ubuntu sous WSL2), terminal Bash, VS Code |
| Versionnement | Git, GitHub, branches, fusions et conflits, pull requests |
| Scripts | Bash (`grep`, `cut`, `sort`, `uniq`, pipes, `set -euo pipefail`) |
| Python | environnements virtuels, CSV et JSON, `pathlib`, gestion des erreurs, nettoyage de données, `psycopg` |
| SQL | CTE, fonctions de fenêtre (`ROW_NUMBER`, `RANK`, `LAG`, `LEAD`, cumuls, moyennes mobiles), `CASE WHEN`, dates, gestion des `NULL` |
| Bases de données | DuckDB, PostgreSQL 16, contraintes (clé primaire, `NOT NULL`, `CHECK`), vues |
| Conteneurs | Docker (images, conteneurs, volumes, ports, réseaux), Dockerfile, Docker Compose |

## Progression

| Semaine | Thème | Contenu | État |
| --- | --- | --- | --- |
| [S0](semaine-00-diagnostic) | Diagnostic | évaluation de départ en Python et en SQL | ✅ |
| [S1](semaine-01-linux-git) | Linux, Git et GitHub | terminal, Git en local et à distance, branches ; **mini-projet** : un script Bash de rapport sur des commandes | ✅ |
| [S2](semaine-02-python) | Python pour la donnée | venv, lecture et écriture CSV/JSON, gestion des erreurs, nettoyage d'un fichier sale avec rejet des lignes invalides | ✅ |
| [S3](semaine-03-sql) | SQL avancé | CTE, fonctions de fenêtre, analyses temporelles, `CASE WHEN`, dates et `NULL` | ✅ |
| [S4](semaine-04-docker) | Docker et PostgreSQL | conteneurs, volumes et ports, images Python avec un Dockerfile, chargement d'un CSV dans PostgreSQL, Docker Compose | ✅ |
| S5 | Ingestion de données | récupération depuis une API, journalisation, chargement | 🔜 |
| S6-S7 | Modélisation et dbt | schéma en étoile, transformations et tests avec dbt | 🔜 |
| S8-S9 | Orchestration | Apache Airflow | 🔜 |
| S10 | Cloud | BigQuery, format Parquet | 🔜 |
| S11-S12 | Projet final | un pipeline de bout en bout, documenté | 🔜 |

## Projets

### [Analyse SQL de la Ligue 1](https://github.com/sarahwaltraut/ligue1-sql-analysis)

Analyse de 3 saisons de Ligue 1 (992 matchs) à partir des données brutes de football-data.co.uk.

- **Version DuckDB** : import et nettoyage des CSV, 7 contrôles qualité, 16 analyses (classements, séries de victoires, moyennes mobiles, fiabilité des cotes des bookmakers).
- **Version PostgreSQL avec Docker** (en cours de finalisation) : un pipeline lancé en une commande avec Docker Compose. Une base PostgreSQL avec contraintes, un chargeur Python conteneurisé, puis l'exécution automatique des contrôles et des analyses.

### [Rapport Bash sur des commandes](semaine-01-linux-git/projet-rapport)

Un script Bash qui analyse un fichier de commandes et produit un rapport d'activité et de qualité : volumes, répartition par statut, chiffre d'affaires, détection des anomalies.

## Structure du dépôt

```
data-engineering-journey/
├── semaine-00-diagnostic/
├── semaine-01-linux-git/
│   └── projet-rapport/          mini-projet Bash
├── semaine-02-python/
│   └── data/                    fichiers d'exercice (CSV, JSON)
├── semaine-03-sql/
└── semaine-04-docker/
    ├── j3/stats/                image Docker : statistiques sur un CSV
    ├── j3/charger/              image Docker : chargement d'un CSV dans PostgreSQL
    ├── j4/                      Docker Compose : PostgreSQL, chargeur et Adminer
    └── notes.md
```

## Reproduire mon environnement

- Windows avec **WSL2** et **Ubuntu**
- **Python 3** avec un environnement virtuel par semaine (`python3 -m venv .venv`)
- **DuckDB** en ligne de commande
- **Docker Engine** et **Docker Compose**, installés directement dans Ubuntu
- **Git** et **VS Code** (extension WSL)

Les mots de passe ne sont jamais commités : chaque projet Compose fournit un fichier `.env.example` à copier en `.env`.

## Ressources utilisées

Toutes gratuites : la documentation officielle de Python, PostgreSQL, DuckDB et Docker, les données ouvertes de [football-data.co.uk](https://www.football-data.co.uk/), puis, pour la suite du parcours, le [Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) et la documentation de dbt et d'Airflow.

## Contact

⟨Ton prénom et ton nom⟩ · [LinkedIn](⟨lien vers ton profil LinkedIn⟩)