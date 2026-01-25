"""Fonctions pour verifier le statut de la partie."""

def a_gagne(score: tuple[int, int]) -> bool:
    """Retourne True si le joueur a gagne."""
    bien_places = score[0]
    # Si les 5 sont bien placés, EZ WIN
    return bien_places == 5

def a_perdu(tours_restants: int) -> bool:
    """Retourne True si le joueur a perdu."""
    # Si plus de tours restants, Skill issue
    return tours_restants <= 0