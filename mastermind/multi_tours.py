"""Mode de jeu multi-tours avec alternance des roles et systeme de score."""
import contextlib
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
from mastermind.mode_deux_joueurs import (
    _nettoyer_ecran,
    _saisie_secrete_joueur1,
)
from mastermind.validation import valider_combinaison


def _afficher_score(score_joueur1: int, score_joueur2: int, output_file: Any = sys.stdout) -> None:
    """Affiche le score actuel."""
    print("\n" + "=" * 60, file=output_file)
    print("SCORE ACTUEL", file=output_file)
    print(f"Joueur 1 : {score_joueur1} victoire(s)", file=output_file)
    print(f"Joueur 2 : {score_joueur2} victoire(s)", file=output_file)
    print("=" * 60 + "\n", file=output_file)


def _afficher_fin_partie(score_joueur1: int, score_joueur2: int, output_file: Any = sys.stdout) -> None:
    """Affiche le resultat final."""
    _nettoyer_ecran()
    print("\n" + "=" * 60, file=output_file)
    print("PARTIE TERMINEE", file=output_file)
    print("=" * 60, file=output_file)
    _afficher_score(score_joueur1, score_joueur2, output_file)
    
    if score_joueur1 > score_joueur2:
        print("Le Joueur 1 remporte la partie !", file=output_file)
    elif score_joueur2 > score_joueur1:
        print("Le Joueur 2 remporte la partie !", file=output_file)
    else:
        print("Match nul !", file=output_file)
    print("=" * 60 + "\n", file=output_file)


def _jouer_un_tour(
    joueur_qui_choisit: int,
    joueur_qui_devine: int,
    input_file: Any,
    output_file: Any,
    taille: int = TAILLE_COMBINAISON,
    max_tours: int = NB_TOURS_MAX
) -> bool:
    """Joue un tour complet."""
    _nettoyer_ecran()
    print(f"\n{'=' * 60}", file=output_file)
    print(f"TOUR : Joueur {joueur_qui_choisit} choisit, Joueur {joueur_qui_devine} devine", file=output_file)
    print(f"{'=' * 60}\n", file=output_file)
    
    print(f"Joueur {joueur_qui_choisit} : Definissez votre combinaison secrete.", file=output_file)
    
    secret = _saisie_secrete_joueur1(taille, output_file, input_file)
    
    _nettoyer_ecran()
    print("\n" * 2, file=output_file)
    print("CONFIGURATION TERMINEE", file=output_file)
    print("Le code secret a ete enregistre et masque.", file=output_file)
    print(
        f">>> Joueur {joueur_qui_devine} : Appuyez sur ENTREE pour commencer a deviner <<<",
        file=output_file,
    )
    if input_file is sys.stdin:
        input()
    else:
        input_file.readline()
    
    _nettoyer_ecran()
    print(f"=== SESSION DE JEU : JOUEUR {joueur_qui_devine} ===", file=output_file)
    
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


def _demander_configuration_partie(
    input_file: Any = sys.stdin,
    output_file: Any = sys.stdout,
) -> tuple[int, int]:
    """Demande la configuration de la partie."""
    print("\n" + "=" * 60, file=output_file)
    print("CONFIGURATION DE LA PARTIE MULTI-TOURS", file=output_file)
    print("=" * 60, file=output_file)
    print("Choisissez le mode de fin de partie :", file=output_file)
    print("1. Apres un nombre de tours predefini", file=output_file)
    print("2. Quand un joueur atteint un nombre de victoires", file=output_file)
    
    while True:
        print("> ", end="", file=output_file)
        with contextlib.suppress(AttributeError): 
            output_file.flush()
            
        choix = input_file.readline().strip()
        
        if choix == "1":
            while True:
                print("Combien de tours voulez-vous jouer ?", file=output_file)
                print("(Le nombre sera arrondi au pair superieur pour equilibrer les roles)", file=output_file)
                print("> ", end="", file=output_file)
                with contextlib.suppress(AttributeError):  # <--- CORRECTION ICI
                    output_file.flush()
                try:
                    nb_tours = int(input_file.readline().strip())
                    if nb_tours > 0:
                        nb_tours_pair = nb_tours if nb_tours % 2 == 0 else nb_tours + 1
                        if nb_tours_pair != nb_tours:
                            print(
                                f"Le nombre de tours a ete ajuste a {nb_tours_pair} "
                                f"(au lieu de {nb_tours}) pour garantir l'equite entre les joueurs.",
                                file=output_file,
                            )
                        return (1, nb_tours_pair)
                    print("Le nombre de tours doit etre positif.", file=output_file)
                except ValueError:
                    print("Veuillez entrer un nombre valide.", file=output_file)
        elif choix == "2":
            while True:
                print("Combien de victoires sont necessaires pour gagner ?", file=output_file)
                print("> ", end="", file=output_file)
                with contextlib.suppress(AttributeError):  # <--- CORRECTION ICI
                    output_file.flush()
                try:
                    nb_victoires = int(input_file.readline().strip())
                    if nb_victoires > 0:
                        return (2, nb_victoires)
                    print("Le nombre de victoires doit etre positif.", file=output_file)
                except ValueError:
                    print("Veuillez entrer un nombre valide.", file=output_file)
        else:
            print("Choix invalide. Tapez 1 ou 2.", file=output_file)

def jouer_multi_tours(
    input_file: Any = sys.stdin,
    output_file: Any = sys.stdout,
    taille: int = TAILLE_COMBINAISON,
    max_tours: int = NB_TOURS_MAX
) -> None:
    """Lance une partie multi-tours."""
    print(f"=== Mastermind : Mode Multi-Tours ({taille} couleurs, {max_tours} tentatives par manche) ===", file=output_file)
    print("Les joueurs alterneront les roles a chaque tour.", file=output_file)
    
    mode_fin, valeur = _demander_configuration_partie(input_file, output_file)
    
    score_joueur1 = 0
    score_joueur2 = 0
    numero_tour = 0
    
    joueur_qui_choisit = 1
    joueur_qui_devine = 2
    
    while True:
        numero_tour += 1
        
        _afficher_score(score_joueur1, score_joueur2, output_file)
        
        victoire_devineur = _jouer_un_tour(
            joueur_qui_choisit,
            joueur_qui_devine,
            input_file,
            output_file,
            taille,
            max_tours
        )
        
        if victoire_devineur:
            if joueur_qui_devine == 1:
                score_joueur1 += 1
            else:
                score_joueur2 += 1
        
        if mode_fin == 1:
            if numero_tour >= valeur:
                break
        else:
            if score_joueur1 >= valeur or score_joueur2 >= valeur:
                break
        
        joueur_qui_choisit, joueur_qui_devine = joueur_qui_devine, joueur_qui_choisit
        
        print("\nAppuyez sur ENTREE pour passer au tour suivant...", file=output_file)
        with contextlib.suppress(AttributeError):  # <--- CORRECTION ICI
            output_file.flush()
            
        if input_file is sys.stdin:
            input()
        else:
            input_file.readline()
    
    _afficher_fin_partie(score_joueur1, score_joueur2, output_file)