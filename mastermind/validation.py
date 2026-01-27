"""Validation des combinaisons."""

from mastermind.config import COULEURS_VALIQUES, TAILLE_COMBINAISON


def valider_combinaison(essai: list[str]) -> bool:
    """Retourne True si la combinaison est valide."""
    if len(essai) != TAILLE_COMBINAISON:
        return False

    return all(couleur in COULEURS_VALIQUES for couleur in essai)