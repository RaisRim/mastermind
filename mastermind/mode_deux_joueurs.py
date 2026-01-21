"""
Le joueur 1 choisit le code secret, le joueur 2 tente de le deviner.
"""

import sys
from mastermind.validation import valider_combinaison
from mastermind.mastermind_game import evaluer_combinaison
from mastermind.game_status import a_gagne, a_perdu
from mastermind.interface import (
    demander_combinaison,
    afficher_resultat,
    afficher_tours_restants,
    afficher_erreur_combinaison
)


NB_TOURS_MAX = 10


def _attendre_joueur2(input_file=sys.stdin, output_file=sys.stdout):

    print("\n" * 3, end="", file=output_file)
    print("=" * 60, file=output_file)
    print("Joueur 2 : détourne le regard et appuie sur Entrée quand tu es prêt", file=output_file)
    print("=" * 60, file=output_file)
    input_file.readline()
    print("\n" * 50, end="", file=output_file)  # Lignes vides pour cacher le code secret


def jouer_deux_joueurs(input_file=sys.stdin, output_file=sys.stdout):

    print("=== Mastermind : mode 2 joueurs ===", file=output_file)
    print("\nJoueur 1, choisis la combinaison secrète (le joueur 2 ne doit pas regarder !)", file=output_file)
    
    # Le joueur 1 choisit le code secret
    secret = None
    while secret is None:
        essai_secret = demander_combinaison("Saisis la combinaison secrète de 5 couleurs.", input_file=input_file, output_file=output_file)
        if valider_combinaison(essai_secret):
            secret = essai_secret
        else:
            afficher_erreur_combinaison(output_file)
    
    # Attendre que le joueur 2 soit pret et effacer l'ecran
    _attendre_joueur2(input_file=input_file, output_file=output_file)
    print("=== Le joueur 2 peut maintenant jouer ===", file=output_file)
    
    tours_restants = NB_TOURS_MAX

    while True:
        afficher_tours_restants(tours_restants, output_file)

        essai = demander_combinaison("Joueur 2, saisis ta combinaison de 5 couleurs.", input_file=input_file, output_file=output_file)

        if not valider_combinaison(essai):
            afficher_erreur_combinaison(output_file)
            continue

        score = evaluer_combinaison(secret, essai)
        bien_places, mal_places = score

        afficher_resultat(bien_places, mal_places, output_file)

        if a_gagne(score):
            print("\nBravo Joueur 2 ! Tu as trouvé la combinaison secrete !", file=output_file)
            return True

        tours_restants -= 1

        if a_perdu(tours_restants):
            print("\nDommage Joueur 2, tu as utilisé toutes tes tentatives.", file=output_file)
            print("La combinaison secrete était :", ", ".join(secret), file=output_file)
            return False

