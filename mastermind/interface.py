"""Fonctions pour l'interaction avec l'utilisateur."""

import sys
from typing import Any

from mastermind.config import COULEURS_VALIQUES, NB_TOURS_MAX, TAILLE_COMBINAISON


def demander_parametres_jeu(input_file: Any = sys.stdin, output_file: Any = sys.stdout) -> tuple[int, int]:
    """Demande à l'utilisateur de configurer la partie."""
    print("\n--- CONFIGURATION DE LA PARTIE ---", file=output_file)
    
    # 1. Choix de la taille (Difficulté)
    print(f"Taille du code secret (défaut {TAILLE_COMBINAISON}, min 3, max 8) :", file=output_file)
    print("> ", end="", file=output_file)
    saisie_taille = input_file.readline().strip()
    
    if saisie_taille.isdigit() and 3 <= int(saisie_taille) <= 8:
        taille = int(saisie_taille)
    else:
        taille = TAILLE_COMBINAISON
        print(f"Valeur par défaut utilisée : {taille}", file=output_file)

    # 2. Choix du nombre de tours
    print(f"Nombre de tentatives (défaut {NB_TOURS_MAX}, choix: 5, 10, 20) :", file=output_file)
    print("> ", end="", file=output_file)
    saisie_tours = input_file.readline().strip()
    
    if saisie_tours in ["5", "10", "20"]:
        tours = int(saisie_tours)
    else:
        tours = NB_TOURS_MAX
        print(f"Valeur par défaut utilisée : {tours}", file=output_file)
        
    print("-" * 30 + "\n", file=output_file)
    return taille, tours

def demander_combinaison(taille: int, input_file: Any = sys.stdin, output_file: Any = sys.stdout) -> list[str]:
    """Demande une combinaison au joueur en précisant la taille attendue."""
    print(f"Saisis une combinaison de {taille} couleurs séparées par des espaces.", file=output_file)
    print("Couleurs possibles :", ", ".join(COULEURS_VALIQUES), file=output_file)
    print("> ", end="", file=output_file)
    
    saisie = input_file.readline().strip()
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


def afficher_erreur_combinaison(taille: int, output_file: Any = sys.stdout) -> None:
    """Affiche un message d'erreur adapté à la taille du jeu."""
    print(f"Combinaison invalide ! Il faut {taille} couleurs parmi :", ", ".join(COULEURS_VALIQUES), file=output_file)