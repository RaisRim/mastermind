"""Solver IA pour resoudre le Mastermind."""

import itertools

from mastermind.config import COULEURS_VALIQUES, NB_TOURS_MAX, TAILLE_COMBINAISON
from mastermind.mastermind_game import evaluer_combinaison


# Argument 'taille' ajouté
def generer_univers_complet(taille: int = TAILLE_COMBINAISON) -> list[list[str]]:
    """Genere toutes les combinaisons possibles pour une taille donnée."""

    return [list(c) for c in itertools.product(COULEURS_VALIQUES, repeat=taille)]


# Arguments 'taille' et 'max_tours' ajoutés
def resoudre_mastermind(
    secret: list[str], 
    taille: int = TAILLE_COMBINAISON, 
    max_tours: int = NB_TOURS_MAX, 
    afficher_progres: bool = False
) -> tuple[bool, int, list[list[str]]]:
    """Resout le Mastermind avec une strategie adaptée à la taille."""
    
    #  On initialise l'univers selon la bonne taille
    possibles = generer_univers_complet(taille)
    
    
    # On génère une ouverture type AABBC adaptée à n'importe quelle longueur.
    essai = [COULEURS_VALIQUES[i // 2] for i in range(taille)]
    
    tours = 0

    historique = []

    if afficher_progres:
        print(f" IA : J'ai {len(possibles)} solutions possibles en tête.")

    while tours < max_tours:
        tours += 1
        
        # IA fait un essai
        historique.append(essai)
        
        # evaluation du score
        score_reel = evaluer_combinaison(secret, essai)
        
        if afficher_progres:
            print(f" Coup {tours} : {essai} -> Score {score_reel}")

        # Victoire ?
        if score_reel == (taille, 0):
            if afficher_progres:
                print(" IA : J'ai trouvé !")
            return True, tours, historique

        nouveaux_possibles = []
        for candidat in possibles:
            score_hypothetique = evaluer_combinaison(candidat, essai)
            
            if score_hypothetique == score_reel:
                nouveaux_possibles.append(candidat)
        
        possibles = nouveaux_possibles
        
        if afficher_progres:
            print(f" Il ne me reste que {len(possibles)} candidats.")

        if not possibles:
            # Cas rare d'incohérence
            return False, tours, historique
            
        essai = possibles[0]

    return False, tours, historique