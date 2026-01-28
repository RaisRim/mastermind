# Mastermind

Mastermind est un jeu de déduction où le joueur doit deviner une combinaison secrète de couleurs. Ce projet implémente une version complète du jeu avec :

- **Mode 1 joueur** : Jouer contre l'ordinateur qui génère une combinaison secrète aléatoire
- **Mode 2 joueurs** : Un joueur définit la combinaison secrète, l'autre essaie de la deviner
- **Mode multi-tours** : Les joueurs alternent les rôles (créateur/devineur) sur plusieurs manches avec système de score
- **Solver IA** : Un algorithme intelligent qui résout le Mastermind de manière optimale
- **Hall of Fame** : Système de classement des meilleurs scores avec persistance dans un fichier JSON
- **Configuration dynamique** : Personnalisation de la taille de la combinaison (3-8) et du nombre de tentatives (5, 10, 20)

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
   - En cas de victoire, vous pouvez enregistrer votre score dans le Hall of Fame
2. **Deux joueurs** : Le joueur 1 définit la combinaison secrète, le joueur 2 essaie de la deviner
3. **Multi-tours** : Les joueurs alternent les rôles sur plusieurs manches
   - Configuration de fin de partie : nombre de tours prédéfini ou nombre de victoires requis
   - Système de score pour suivre les victoires de chaque joueur

### Configuration de la partie

Avant chaque partie, vous pouvez configurer :

- **Taille de la combinaison** : Entre 3 et 8 couleurs (défaut : 5)
- **Nombre de tentatives** : 5, 10 ou 20 (défaut : 10)

### Règles du jeu

- Vous devez deviner une combinaison de couleurs parmi 8 disponibles : Rouge, Bleu, Jaune, Vert, Orange, Violet, Blanc, Rose
- La taille de la combinaison et le nombre de tentatives sont configurables
- Après chaque tentative, vous obtenez :
  - Le nombre de couleurs **bien placées** (bonne couleur à la bonne position)
  - Le nombre de couleurs **mal placées** (bonne couleur mais mauvaise position)

### Hall of Fame

Le jeu enregistre automatiquement les meilleurs scores dans le fichier `hall_of_fame.json` :

- Accessible uniquement en mode "Jouer contre l'ordinateur" lors d'une victoire
- Conserve le top 10 des meilleurs scores
- Affichage du classement avec le rang, le nom, la taille et le nombre d'essais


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

## Architecture du projet

Le projet est organisé en modules modulaires pour une meilleure maintenabilité :

### Modules principaux

- **`config.py`** : Configuration centralisée (couleurs, taille par défaut, nombre de tours)
- **`interface.py`** : Fonctions d'interaction avec l'utilisateur (saisie, affichage)
- **`validation.py`** : Validation des combinaisons saisies par les joueurs
- **`game_status.py`** : Gestion du statut du jeu (victoire, défaite)
- **`mastermind_game.py`** : Logique principale d'évaluation des combinaisons
- **`secretcode_generator.py`** : Génération aléatoire du code secret
- **`scores.py`** : Gestion des scores et du Hall of Fame (chargement, sauvegarde, affichage)
- **`ai_solver.py`** : Algorithme intelligent de résolution du Mastermind

### Modes de jeu

- **`mode_ordinateur.py`** : Implémentation du mode 1 joueur avec intégration du Hall of Fame
- **`mode_deux_joueurs.py`** : Implémentation du mode 2 joueurs
- **`multi_tours.py`** : Implémentation du mode multi-tours avec alternance des rôles et système de score

### Point d'entrée

- **`__main__.py`** : Point d'entrée principal qui orchestre le choix du mode et la configuration

Cette architecture modulaire facilite :
- La maintenance et l'évolution du code
- Les tests unitaires (chaque module peut être testé indépendamment)
- La réutilisabilité des composants
- La séparation des responsabilités

## Auteurs

Voir le fichier [AUTHORS](AUTHORS) pour la liste des contributeurs.

## Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.


