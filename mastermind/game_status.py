"""Fonctions pour verifier le statut de la partie."""

from mastermind.config import TAILLE_COMBINAISON


# Ajout de l'argument 'taille' avec valeur par défaut
def a_gagne(score: tuple[int, int], taille: int = TAILLE_COMBINAISON) -> bool:
    """Retourne True si le joueur a gagne (tous les pions bien placés)."""
    bien_places = score[0]
    # Comparaison avec la taille dynamique
    return bien_places == taille

def a_perdu(tours_restants: int) -> bool:
    """Retourne True si le joueur a perdu."""
    return tours_restants <= 0