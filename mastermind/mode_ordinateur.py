"""Mode de jeu contre l'ordinateur."""

import sys
from typing import Any

from mastermind.config import NB_TOURS_MAX, TAILLE_COMBINAISON
from mastermind.game_status import a_gagne, a_perdu
from mastermind.interface import (
    afficher_erreur_combinaison,
    afficher_message_defaite,
    afficher_message_victoire,
    afficher_resultat,
    afficher_tours_restants,
    demander_combinaison,
)
from mastermind.mastermind_game import evaluer_combinaison
from mastermind.scores import afficher_hall_of_fame, ajouter_score
from mastermind.secretcode_generator import generer_code_secret
from mastermind.validation import valider_combinaison


def jouer_contre_ordinateur(
    secret: list[str] | None = None, 
    taille: int = TAILLE_COMBINAISON, 
    max_tours: int = NB_TOURS_MAX, 
    input_file: Any = sys.stdin, 
    output_file: Any = sys.stdout
) -> bool:
    """Lance une partie contre l'ordinateur avec configuration dynamique."""
    
    print(f"=== Mastermind : mode 1 joueur ({taille} couleurs, {max_tours} tours) ===", file=output_file)
    
    if secret is None:
        secret = generer_code_secret(taille)
    
    # Initialiser les tours avec la valeur choisie
    tours_restants = max_tours

    while True:
        afficher_tours_restants(tours_restants, output_file)

        essai = demander_combinaison(taille, input_file=input_file, output_file=output_file)

        if not valider_combinaison(essai, taille):
            afficher_erreur_combinaison(taille, output_file)
            continue

        score = evaluer_combinaison(secret, essai)
        bien_places, mal_places = score

        afficher_resultat(bien_places, mal_places, output_file)

        if a_gagne(score, taille):
            afficher_message_victoire(output_file)
            
            # HALL OF FAME LOGIC
            essais_utilises = max_tours - tours_restants + 1
            
            print(f"Won in {essais_utilises} tries.", file=output_file)
            print("Enter your name for the Hall of Fame: ", end="", file=output_file)
            try:
                output_file.flush()
            except AttributeError:
                pass
            
            # 2. Get player name
            if input_file is sys.stdin:
                nom = input().strip()
            else:
                nom = input_file.readline().strip()
            
            if nom:
                ajouter_score(nom, essais_utilises)
                afficher_hall_of_fame(output_file)
            
            return True

        tours_restants -= 1

        if a_perdu(tours_restants):
            afficher_message_defaite(secret, output_file)
            return False