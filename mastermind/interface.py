"""
Ces fonctions gèrent l'interaction avec l'utilisateur (saisie, affichage).
"""

import sys
from mastermind.secretcode_generator import COULEURS_VALIQUES


def demander_combinaison(prompt="Saisis une combinaison de 5 couleurs séparées par des espaces.", input_file=sys.stdin, output_file=sys.stdout):

    print(prompt, file=output_file)
    print("Couleurs possibles :", ", ".join(COULEURS_VALIQUES), file=output_file)
    print("> ", end="", file=output_file)
    saisie = input_file.readline().strip()
    # On découpe la chaîne sur les espaces et on enlève les blancs superflus
    essai = [c.strip() for c in saisie.split() if c.strip() != ""]
    return essai


def afficher_resultat(bien_places, mal_places, output_file=sys.stdout):

    print(f"Résultat : {bien_places} bien placé(s), {mal_places} mal placé(s).", file=output_file)


def afficher_message_victoire(output_file=sys.stdout):

    print("\nBravo ! Tu as trouvé la combinaison secrète !", file=output_file)


def afficher_message_defaite(secret, output_file=sys.stdout):

    print("\nDommage, tu as utilisé toutes tes tentatives.", file=output_file)
    print("La combinaison secrète était :", ", ".join(secret), file=output_file)


def afficher_tours_restants(tours_restants, output_file=sys.stdout):

    print(f"\nIl te reste {tours_restants} tentative(s).", file=output_file)


def afficher_erreur_combinaison(output_file=sys.stdout):

    print("Combinaison invalide ! Il faut 5 couleurs parmi :", ", ".join(COULEURS_VALIQUES), file=output_file)

