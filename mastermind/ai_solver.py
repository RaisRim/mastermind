"""Solver IA pour resoudre le Mastermind."""

import itertools

from mastermind.config import COULEURS_VALIQUES, NB_TOURS_MAX, TAILLE_COMBINAISON
from mastermind.mastermind_game import evaluer_combinaison


def generer_univers_complet() -> list[list[str]]:
    """Genere toutes les combinaisons possibles."""
    # Génère toutes les combinaisons possibles de codes
    return [list(c) for c in itertools.product(COULEURS_VALIQUES, repeat=TAILLE_COMBINAISON)]

def resoudre_mastermind(secret: list[str], afficher_progres: bool = False) -> tuple[bool, int, list[list[str]]]:
    """Resout le Mastermind avec une strategie optimale."""
    # 1. On initialise l'univers des possibles
    possibles = generer_univers_complet()
    
    # 2. Stratégie du "Meilleur Premier Coup(choisir AABBC est statistiquement meilleur)
    c1, c2, c3 = COULEURS_VALIQUES[0], COULEURS_VALIQUES[1], COULEURS_VALIQUES[2]
    essai = [c1, c1, c2, c2, c3]
    
    tours = 0
    max_tours = NB_TOURS_MAX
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
        if score_reel == (TAILLE_COMBINAISON, 0):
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

        # --- PHASE D : CHOIX SUIVANT ---
        if not possibles:
            print(" Erreur : plus aucun candidat possible !")
            return False, tours, historique
            
        # On prend simplement le premier survivant de la liste filtrée
        essai = possibles[0]

    return False, tours, historique