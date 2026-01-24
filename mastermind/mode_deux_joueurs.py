"""Mode de jeu a deux joueurs."""

import os
import sys
from typing import Any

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
from mastermind.secretcode_generator import COULEURS_VALIQUES
from mastermind.validation import valider_combinaison

NB_TOURS_MAX = 10

def _nettoyer_ecran() -> None:
    os.system('cls' if os.name == 'nt' else 'clear')

def _saisie_secrete_joueur1(output_file: Any, input_file: Any) -> list[str]:
    """Gère la configuration du code secret par le Joueur 1 (Saisie visible mais compatible tests)."""
    while True:
        _nettoyer_ecran()
        print("=== CONFIGURATION DE LA PARTIE (JOUEUR 1) ===", file=output_file)
        print("Veuillez définir la combinaison secrète.", file=output_file)
        print("-" * 60, file=output_file)
        print("Couleurs disponibles :", ", ".join(COULEURS_VALIQUES).upper(), file=output_file)
        print("-" * 60, file=output_file)
        print("⚠️  Assurez-vous que le Joueur 2 ne regarde pas votre écran !\n", file=output_file)

        # CORRECTION ICI : On utilise input_file au lieu de input()
        print("Saisissez votre code (séparé par des espaces) :", file=output_file)
        print("> ", end="", file=output_file)
        saisie = input_file.readline().strip()

        essai_secret = [c.strip() for c in saisie.split() if c.strip() != ""]

        if valider_combinaison(essai_secret):
            print("-" * 60, file=output_file)
            print(f"Votre choix : {' '.join(essai_secret).upper()}", file=output_file)
            
            # CORRECTION ICI AUSSI : Confirmation compatible tests
            print("Valider cette combinaison et cacher l'écran ? (o/n) > ", end="", file=output_file)
            confirm = input_file.readline().strip().lower()
            
            if confirm == 'o':
                return essai_secret
        else:
            afficher_erreur_combinaison(output_file)
            # Pour éviter de bloquer les tests avec un input() vide inutile
            print("\nAppuyez sur Entrée pour recommencer...", file=output_file)
            # On lit juste une ligne pour simuler la pause, si nécessaire
            # input_file.readline() 

def jouer_deux_joueurs(input_file: Any = sys.stdin, output_file: Any = sys.stdout) -> bool:
    """Lance une partie en mode deux joueurs."""
    secret = _saisie_secrete_joueur1(output_file, input_file)
    
    _nettoyer_ecran()
    print("\n" * 2, file=output_file)
    print("CONFIGURATION TERMINÉE", file=output_file)
    print("Le code secret a été enregistré et masqué.", file=output_file)
    
    # CORRECTION : On évite input() bloquant ici aussi pour les tests
    print(">>> Joueur 2 : Appuyez sur ENTRÉE pour lancer la session <<<", file=output_file)
    if input_file is sys.stdin:
        input() # Pause réelle seulement si c'est un vrai joueur
    else:
        input_file.readline() # Pause simulée pour les tests
    
    _nettoyer_ecran()

    print("=== SESSION DE JEU : JOUEUR 2 ===", file=output_file)
    tours_restants = NB_TOURS_MAX
    
    while True:
        afficher_tours_restants(tours_restants, output_file)
        essai = demander_combinaison("Votre proposition :", input_file, output_file)
        
        if not valider_combinaison(essai):
            afficher_erreur_combinaison(output_file)
            continue
            
        score = evaluer_combinaison(secret, essai)
        afficher_resultat(score[0], score[1], output_file)
        
        if a_gagne(score):
            afficher_message_victoire(output_file)
            return True
            
        tours_restants -= 1
        if a_perdu(tours_restants):
            afficher_message_defaite(secret, output_file)
            return False