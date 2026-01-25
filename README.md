# Mastermind

Mastermind est un jeu de déduction où le joueur doit deviner une combinaison secrète de couleurs. Ce projet implémente une version complète du jeu avec :

- **Mode 1 joueur** : Jouer contre l'ordinateur qui génère une combinaison secrète aléatoire
- **Mode 2 joueurs** : Un joueur définit la combinaison secrète, l'autre essaie de la deviner
- **Solver IA** : Un algorithme intelligent qui résout le Mastermind de manière optimale

## Prérequis

- Python 3.12 ou supérieur


## Installation

### Installation depuis les sources

1. Clonez le dépôt :
```bash
git clone https://gitlabense.imtbs-tsp.eu/rim.rais/csc4203_mastermind_rais_yaou.git
cd csc4203_mastermind_rais_yaou
```

2. Créez un environnement virtuel :
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows : venv\Scripts\activate
```

3. Installez les dépendances :
```bash
pip install -r requirements.txt
```

### Installation avec Docker

1. Construisez l'image Docker :
```bash
docker build -t mastermind .
```

2. Lancez le conteneur :
```bash
docker run -it mastermind
```

## Utilisation

### Lancer le jeu

Une fois les dépendances installées, lancez le jeu avec :

```bash
python -m mastermind
```

### Modes de jeu

Au lancement, vous devrez choisir un mode :

1. **Jouer contre l'ordinateur** : L'ordinateur génère une combinaison secrète que vous devez deviner
2. **Deux joueurs** : Le joueur 1 définit la combinaison secrète, le joueur 2 essaie de la deviner

### Règles du jeu

- Vous devez deviner une combinaison de **5 couleurs** parmi 8 disponibles
- Vous avez **NB_TOURS_MAX = 10 tentatives** maximum
- Après chaque tentative, vous obtenez :
  - Le nombre de couleurs **bien placées** (bonne couleur à la bonne position)
  - Le nombre de couleurs **mal placées** (bonne couleur mais mauvaise position)


## Intégration continue (CI)

Le projet utilise **GitLab CI** afin d’automatiser les vérifications de qualité
du code, l’exécution des tests et la publication des releases.

Le pipeline est structuré en plusieurs étapes :

- **Check** :
  - analyse statique du code avec **Ruff** (linting et formatage),
  - vérification statique des types avec **MyPy**.

- **Build** :
  - construction du package Python.

- **Test** :
  - exécution des tests unitaires avec **Pytest**,
  - mesure de la couverture de code avec **pytest-cov**,
  - échec du pipeline si la couverture est inférieure à **90 %**.

- **Publish** :
  - publication automatique du package lors d’un tag de release.

Les branches **main** et **dev** sont protégées et toute évolution du code passe
par une **Merge Request validée par la CI**.

## Auteurs

Voir le fichier [AUTHORS](AUTHORS) pour la liste des contributeurs.

## Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.


