"""Mode de jeu a deux joueurs."""

import os
import sys
from typing import Any

from mastermind.config import COULEURS_VALIQUES, NB_TOURS_MAX, TAILLE_COMBINAISON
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
from mastermind.validation import valider_combinaison


def _nettoyer_ecran() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def _saisie_secrete_joueur1(taille: int, output_file: Any, input_file: Any) -> list[str]:
    """Gère la configuration du code secret par le Joueur 1."""
    while True:
        _nettoyer_ecran()
        print("=== CONFIGURATION DE LA PARTIE (JOUEUR 1) ===", file=output_file)
        print(f"Veuillez définir la combinaison secrète de {taille} couleurs.", file=output_file)
        print("-" * 60, file=output_file)
        print(
            "Couleurs disponibles :",
            ", ".join(COULEURS_VALIQUES),
            file=output_file,
        )
        print("-" * 60, file=output_file)
        print(
            "Assurez-vous que le Joueur 2 ne regarde pas votre écran !\n",
            file=output_file,
        )

        print("Saisissez votre code (séparé par des espaces) :", file=output_file)
        print("> ", end="", file=output_file)
        saisie = input_file.readline().strip()

        essai_secret = [c.strip().capitalize() for c in saisie.split() if c.strip() != ""]

        
        if valider_combinaison(essai_secret, taille):
            print("-" * 60, file=output_file)
            print(f"Votre choix : {' '.join(essai_secret).upper()}", file=output_file)
            print(
                "Valider cette combinaison et cacher l'écran ? (o/n) > ",
                end="",
                file=output_file,
            )
            try:
                output_file.flush()
            except AttributeError:
                pass
                
            confirm = input_file.readline().strip().lower()

            if confirm == "o":
                return essai_secret
            else:
                print(
                    "Vous devez répondre 'o' pour valider. Recommencez.",
                    file=output_file,
                )
                if input_file is sys.stdin:
                    input()
        else:
            
            afficher_erreur_combinaison(taille, output_file)
            print("\nAppuyez sur Entrée pour recommencer...", file=output_file)
            if input_file is sys.stdin:
                input() 



def jouer_deux_joueurs(
    taille: int = TAILLE_COMBINAISON,
    max_tours: int = NB_TOURS_MAX,
    input_file: Any = sys.stdin, 
    output_file: Any = sys.stdout
) -> bool:
    """Lance une partie en mode deux joueurs."""
    
    secret = _saisie_secrete_joueur1(taille, output_file, input_file)

    _nettoyer_ecran()
    print("\n" * 2, file=output_file)
    print("CONFIGURATION TERMINÉE", file=output_file)
    print("Le code secret a été enregistré et masqué.", file=output_file)

    print(
        ">>> Joueur 2 : Appuyez sur ENTRÉE pour lancer la session <<<", file=output_file
    )
    if input_file is sys.stdin:
        input()
    else:
        input_file.readline()

    _nettoyer_ecran()

    print(f"=== SESSION DE JEU : JOUEUR 2 ({taille} couleurs, {max_tours} tours) ===", file=output_file)
    
    tours_restants = max_tours

    while True:
        afficher_tours_restants(tours_restants, output_file)
        
        essai = demander_combinaison(taille, input_file, output_file)

        if not valider_combinaison(essai, taille):
            afficher_erreur_combinaison(taille, output_file)
            continue

        score = evaluer_combinaison(secret, essai)
        afficher_resultat(score[0], score[1], output_file)

        if a_gagne(score, taille):
            afficher_message_victoire(output_file)
            return True

        tours_restants -= 1
        if a_perdu(tours_restants):
            afficher_message_defaite(secret, output_file)
            return False