"""Fonctions pour l'interaction avec l'utilisateur."""

import sys
from typing import Any

from mastermind.config import COULEURS_VALIQUES, TAILLE_COMBINAISON


def demander_combinaison(prompt: str = f"Saisis une combinaison de {TAILLE_COMBINAISON} couleurs séparées par des espaces.", input_file: Any = sys.stdin, output_file: Any = sys.stdout) -> list[str]:
    """Demande une combinaison au joueur."""
    print(prompt, file=output_file)
    print("Couleurs possibles :", ", ".join(COULEURS_VALIQUES), file=output_file)
    print("> ", end="", file=output_file)
    saisie = input_file.readline().strip()
    # On découpe la chaîne sur les espaces et on enlève les blancs superflus
    essai = [c.strip().capitalize() for c in saisie.split() if c.strip() != ""]
    return essai


def afficher_resultat(bien_places: int, mal_places: int, output_file: Any = sys.stdout) -> None:
    """Affiche le resultat d'un essai."""
    print(f"Résultat : {bien_places} bien placé(s), {mal_places} mal placé(s).", file=output_file)


def afficher_message_victoire(output_file: Any = sys.stdout) -> None:
    """Affiche le message de victoire."""
    print("\nBravo ! Tu as trouvé la combinaison secrète !", file=output_file)


def afficher_message_defaite(secret: list[str], output_file: Any = sys.stdout) -> None:
    """Affiche le message de defaite."""
    print("\nDommage, tu as utilisé toutes tes tentatives.", file=output_file)
    print("La combinaison secrète était :", ", ".join(secret), file=output_file)


def afficher_tours_restants(tours_restants: int, output_file: Any = sys.stdout) -> None:
    """Affiche le nombre de tours restants."""
    print(f"\nIl te reste {tours_restants} tentative(s).", file=output_file)


def afficher_erreur_combinaison(output_file: Any = sys.stdout) -> None:
    """Affiche un message d'erreur pour combinaison invalide."""
    print(f"Combinaison invalide ! Il faut {TAILLE_COMBINAISON} couleurs parmi :", ", ".join(COULEURS_VALIQUES), file=output_file)

