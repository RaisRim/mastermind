"""Module pour le mode de jeu Multi-tours (Best of N)."""
import io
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
from mastermind.mode_deux_joueurs import _nettoyer_ecran, _saisie_secrete_joueur1
from mastermind.validation import valider_combinaison


def _afficher_score(victoires_j1: int, victoires_j2: int, output_file: Any) -> None:
    """Affiche le score actuel."""
    print("\n" + "=" * 30, file=output_file)
    print("       SCORE ACTUEL       ", file=output_file)
    print("=" * 30, file=output_file)
    print(f"Joueur 1 : {victoires_j1} victoire(s)", file=output_file)
    print(f"Joueur 2 : {victoires_j2} victoire(s)", file=output_file)
    print("=" * 30 + "\n", file=output_file)


def _afficher_fin_partie(victoires_j1: int, victoires_j2: int, output_file: Any) -> None:
    """Affiche le résultat final de la série."""
    print("\n" + "#" * 40, file=output_file)
    print("         PARTIE TERMINEE          ", file=output_file)
    print("#" * 40, file=output_file)
    print(f"Score Final : Joueur 1 [{victoires_j1}] - [{victoires_j2}] Joueur 2", file=output_file)
    
    if victoires_j1 > victoires_j2:
        print("\n>>> Le Joueur 1 remporte la partie ! <<<", file=output_file)
    elif victoires_j2 > victoires_j1:
        print("\n>>> Le Joueur 2 remporte la partie ! <<<", file=output_file)
    else:
        print("\n>>> Match nul ! <<<", file=output_file)


def _demander_configuration_partie(input_file: Any, output_file: Any) -> tuple[int, int]:
    """Demande le type de partie (Nombre de tours ou Nombre de victoires)."""
    while True:
        print("\n--- CONFIGURATION MULTI-TOURS ---", file=output_file)
        print("1. Jouer un nombre fixe de tours", file=output_file)
        print("2. Premier à X victoires", file=output_file)
        print("> ", end="", file=output_file)
        
        try:
            choix = input_file.readline().strip()
            mode = int(choix)
            if mode not in [1, 2]:
                raise ValueError
            
            if mode == 1:
                print("Combien de tours voulez-vous jouer ? (ex: 2, 4, 6)", file=output_file)
            else:
                print("Combien de victoires pour gagner ? (ex: 3)", file=output_file)
                
            print("> ", end="", file=output_file)
            valeur = int(input_file.readline().strip())
            
            if valeur <= 0:
                print("La valeur doit être positive.", file=output_file)
                continue
            
            # Règle d'équité pour le mode tours fixes
            if mode == 1 and valeur % 2 != 0:
                valeur += 1
                print(f"Note : Le nombre de tours a été ajusté à {valeur} pour que chaque joueur devine autant de fois.", file=output_file)
                
            return mode, valeur

        except ValueError:
            print("Saisie invalide. Veuillez entrer un nombre correct.", file=output_file)


def _jouer_un_tour(
    devineur_id: int, 
    codificateur_id: int, 
    input_file: Any, 
    output_file: Any,
    taille: int = TAILLE_COMBINAISON,
    max_tours: int = NB_TOURS_MAX
) -> bool:
    """Joue une manche complète. Retourne True si le devineur gagne."""
    
    # Phase 1 : Codification
    # On réutilise la logique de saisie secrète du mode 2 joueurs
    # Mais on adapte l'affichage pour dire "Joueur X définit le code"
    _nettoyer_ecran()
    print(f"\n--- TOUR DE JEU : JOUEUR {codificateur_id} DEFINIT LE CODE ---", file=output_file)
    
    # On utilise la fonction existante en lui passant les bons fichiers
    secret = _saisie_secrete_joueur1(taille, output_file, input_file)
    
    # Phase 2 : Déduction
    _nettoyer_ecran()
    print(f"\n--- TOUR DE JEU : JOUEUR {devineur_id} DEVINE ---", file=output_file)
    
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


def jouer_multi_tours(
    input_file: Any = sys.stdin, 
    output_file: Any = sys.stdout,
    taille: int = TAILLE_COMBINAISON, 
    max_tours: int = NB_TOURS_MAX
) -> None:
    """Lance une partie complète en mode multi-tours."""
    
    mode, objectif = _demander_configuration_partie(input_file, output_file)
    
    victoires = {1: 0, 2: 0}
    tour_actuel = 0
    
    while True:
        # Vérification des conditions de fin
        if mode == 1 and tour_actuel >= objectif:
            break
        if mode == 2 and (victoires[1] >= objectif or victoires[2] >= objectif):
            break
            
        tour_actuel += 1
        
        # Détermination des rôles
        # Tour impair (1, 3...) : J1 définit, J2 devine
        # Tour pair (2, 4...) : J2 définit, J1 devine
        if tour_actuel % 2 != 0:
            codificateur = 1
            devineur = 2
        else:
            codificateur = 2
            devineur = 1
            
        print(f"\n>>> MANCHE {tour_actuel} <<<", file=output_file)
        
        a_gagne_manche = _jouer_un_tour(devineur, codificateur, input_file, output_file, taille, max_tours)
        
        if a_gagne_manche:
            victoires[devineur] += 1
            
        _afficher_score(victoires[1], victoires[2], output_file)
        
        # Petite pause entre les manches si ce n'est pas la fin
        est_fini = (mode == 1 and tour_actuel >= objectif) or \
                   (mode == 2 and max(victoires.values()) >= objectif)
                   
        if not est_fini:
            print("Appuyez sur Entrée pour passer à la manche suivante...", file=output_file)
            if input_file is sys.stdin:
                input()
            else:
                input_file.readline()

    _afficher_fin_partie(victoires[1], victoires[2], output_file)

def test_jouer_multi_tours_custom_taille():
    """Test avec une configuration personnalisée (taille 4)."""
    inputs = [
        "1", 
        "2", 
        # Tour 1: J1 définit (4 couleurs), J2 devine
        "Rouge Bleu Rouge Bleu",
        "o",
        "",
        "Rouge Bleu Rouge Bleu",
        "",
        # Tour 2: J2 définit (4 couleurs), J1 devine
        "Bleu Rouge Bleu Rouge",
        "o",
        "",
        "Bleu Rouge Bleu Rouge",
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()

    jouer_multi_tours(
        input_file=input_file, 
        output_file=output_file, 
        taille=4 
    )

    output = output_file.getvalue()
    assert "PARTIE TERMINEE" in output
    assert "victoire(s)" in output