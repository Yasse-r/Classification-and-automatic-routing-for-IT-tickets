# Classification-and-automatic-routing-for-IT-tickets

## 1. Présentation du projet

Ce projet consiste à concevoir et développer un système intelligent de classification et de routage automatique des tickets de support informatique en utilisant le **Traitement Automatique du Langage Naturel (TAL / NLP)** et des techniques de Machine Learning.

L'objectif est d'analyser automatiquement le contenu des tickets soumis par les utilisateurs, d'identifier la nature du problème et de les orienter vers l'équipe technique appropriée.

Le système vise à réduire le temps de traitement des demandes, améliorer leur organisation et faciliter le travail des équipes de support.

## 2. Objectifs

Les principaux objectifs du projet sont :

- Analyser et prétraiter les descriptions textuelles des tickets.
- Extraire les informations pertinentes à partir du texte.
- Classifier automatiquement les tickets selon leur contenu.
- Évaluer l'algorithme de classification.
- Proposer un routage automatique vers l'équipe compétente.

## 3. Catégories de classification

Le système repose initialement sur cinq catégories :

| Catégorie | Description |
|---|---|
| Réseau | Problèmes de connexion, Wi-Fi, Internet, DNS et réseau local. |
| Compte & Accès | Problèmes d'authentification, mots de passe, comptes et permissions. |
| Matériel | Pannes d'ordinateurs, périphériques et équipements informatiques. |
| Messagerie | Problèmes liés aux e-mails, à l'envoi et à la réception des messages. |
| Logiciel | Erreurs applicatives, installations, mises à jour et dysfonctionnements logiciels. |

## 4. Approche technique

Le développement du système suivra plusieurs étapes :

1. **Collecte des données :** acquisition et préparation d'un jeu de données contenant des tickets de support informatique.
2. **Exploration des données :** analyse de la distribution des catégories, des textes et des éventuelles données manquantes.
3. **Prétraitement NLP :** nettoyage du texte, normalisation, tokenisation et suppression éventuelle des mots vides.
4. **Vectorisation :** transformation des textes en représentations numériques, notamment avec TF-IDF.
5. **Classification :** entraînement et comparaison de plusieurs modèles de Machine Learning.
6. **Évaluation :** analyse des performances avec Accuracy, Precision, Recall, F1-score et matrice de confusion.
7. **Routage automatique :** affectation des tickets aux équipes appropriées en fonction de la catégorie prédite.

## 5. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage principal |
| Pandas / NumPy | Manipulation et analyse des données |
| Scikit-learn | Machine Learning et classification |
| NLTK / spaCy | Prétraitement du texte |
| Matplotlib / Seaborn | Visualisation des données et résultats |
| Jupyter Notebook | Expérimentation et analyse |
| Git / GitHub | Gestion de versions et collaboration |

*Les technologies pourront évoluer/changer au cours du développement.*

## 6. Structure du projet

```text
ticket_router/
├── app/                  # interface only (Streamlit)
│   └── main.py
├── src/                  # logic only (no UI code here)
│   ├── __init__.py
│   ├── routing.py
│   ├── config.py
│   ├── preprocess.py     # raw -> processed
│   ├── train.py
│   └── predict.py
├── data/
│   ├── raw/              # original tickets, never modified
│   └── processed/        # cleaned data used for training
├── models/               # trained .joblib files
├── reports/              # metrics + confusion matrices
├── tests/
├── README.md
├── requirements.txt
└── .gitignore
```

## 7. Installation et exécution

### Prérequis

- Python 3.10 ou supérieur
- Git
- pip

### Installation

```bash
git clone <URL_DU_DEPOT>
cd ticket-classification-routing

python -m venv .venv
```

Activation de l'environnement virtuel sous Windows :

```powershell
.venv\Scripts\Activate.ps1
```

Installation des dépendances :

```bash
pip install -r requirements.txt
```


## 8. Auteurs

Projet réalisé dans le cadre d'un travail universitaire.

- Yasse-r
- sdmhocine
