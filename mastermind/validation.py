"""Validation des combinaisons."""

from mastermind.config import COULEURS_VALIQUES, TAILLE_COMBINAISON


def _normaliser_couleur(couleur: str) -> str:
    """Normalise une couleur avec majuscule initiale."""
    return couleur.capitalize()


def valider_combinaison(essai: list[str]) -> bool:
    """Retourne True si la combinaison est valide."""
    if len(essai) != TAILLE_COMBINAISON:
        return False

    couleurs_normalisees = [_normaliser_couleur(c) for c in COULEURS_VALIQUES]
    essai_normalise = [_normaliser_couleur(c) for c in essai]
    return all(couleur in couleurs_normalisees for couleur in essai_normalise)