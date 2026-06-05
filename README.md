# SEC Financial Data Pipeline 🚀

Ce projet implémente un pipeline ETL (Extraction, Transformation, Chargement) robuste orchestré par **Apache Airflow** et développé via **Astro CLI (Docker)**. Il extrait les données financières d'entreprises américaines issues de la SEC (Securities and Exchange Commission) depuis Kaggle, applique un nettoyage et une normalisation des structures JSON imbriquées, puis charge les données de manière optimisée dans une base de données **MySQL**.

## 📌 Architecture du Projet

Le projet suit une structure modulaire stricte, permettant de dissocier la logique de traitement de l'orchestration :

```text
Sec_financial_data_pipeline/
├── dags/
│   └── dag_financial_data_pipeline.py  # Définition de l'orchestration Airflow
├── include/
│   └── financial_data_pipeline/
│       ├── config.py                   # Configuration et variables d'environnement
│       ├── extract.py                  # Module de téléchargement (Kaggle)
│       ├── transform.py                # Module de parsing JSON & Pandas
│       └── load.py                     # Module d'insertion MySQL (SQLAlchemy)
├── packages.txt                      
└── requirements.txt                    # Dépendances Python (pandas, sqlalchemy, etc.)
```

## ⚙️ Détails du Pipeline ETL

Le pipeline est orchestré sous forme de Directed Acyclic Graph (DAG) et est composé de 3 tâches séquentielles interconnectées par le système d'échange de données XCom d'Airflow :

```Plaintext
[ Extract Data ] ──(Liste chemins fichiers)──> [ Transform Data ] ──(Données JSON nettoyées)──> [ Load Data ]
```

**1. Extraction (`extract.py`)**

- Se connecte à l'API Kaggle via la bibliothèque kagglehub.

- Télécharge le jeu de données contenant les rapports financiers de la SEC au format JSON.

- Transmet la liste des chemins de fichiers locaux à la tâche suivante.

**2. Transformation (`transform.py`)**

- Analyse les fichiers JSON bruts (limité à un échantillon de contrôle de 1000 fichiers).

- Aplatit l'arborescence et extrait les dimensions d'identification (``symbol``, ``year``, ``quarter``, ``country``, etc.).

- Parcourt et extrait de manière itérative les métriques financières imbriquées issues du bilan (Balance Sheet - ``bs``), du tableau des flux de trésorerie (Cash Flow - ``cf``) et du compte de résultat (Income Statement - ``ic``).

- Génère un DataFrame ``pandas`` unifié, converti en dictionnaire sérialisable pour le transport.

**3. Chargement (``load.py``)**

-Reconstruit le DataFrame et initie une connexion sécurisée vers la base MySQL à l'aide de ``SQLAlchemy`` et ``pymysql``.

-Insère les données de manière itérative par paquets de 1000 lignes (chunksize=1000) pour maîtriser la consommation de mémoire.

-Utilise un bloc ``try/except/finally`` garantissant la libération des connexions à la base de données même en cas d'échec informatique.

## 🛠️ Prérequis
Pour exécuter ce projet localement, assurez-vous de disposer de :

- Docker Desktop installé et démarré.

- Astro CLI (gérant l'environnement Airflow isolé).

## 🚀 Installation et Démarrage

**1. Configuration de l'environnement**

Créez ou modifiez le fichier `.env` à la racine de votre projet Astro pour y intégrer les identifiants de votre base de données MySQL :

``` Extrait de code
MySQL_HOST=localhost
MySQL_PORT=3306
MySQL_USER=nom_utilisateur
MySQL_PASSWORD=mot_de_passe
MYSQL_HOST=host.docker.internal
MySQL_DATABASE=sec_financials_data.db
```
**2. Lancement d'Airflow**

Démarrez l'environnement de développement local en exécutant la commande suivante dans votre terminal :

```Bash
astro dev start
```
Cette commande initialise et configure automatiquement les conteneurs Docker pour le serveur web, le scheduler et la base de données d'Airflow.

**3. Exécution du DAG**

1- Ouvrez votre navigateur internet et accédez à l'interface d'Airflow : ``http://localhost:8080``.

2- Connectez-vous avec les identifiants par défaut d'Astro (généralement ``admin`` / ``admin``).

3- Recherchez le DAG nommé ``financial_data_pipeline``.

4- Activez-le (Unpause) et déclenchez-le manuellement (Trigger DAG).

## 🔍 Outils techniques utilisés

- Orchestration : Apache Airflow (Astro CLI Runtime)

- Traitement de données : Python 3.12, Pandas

- Base de données : MySQL, SQLAlchemy

- Source de données : API KaggleHub, Fichiers JSON SEC