"""Validation des combinaisons."""

from mastermind.config import COULEURS_VALIQUES, TAILLE_COMBINAISON

def _normaliser_couleur(couleur: str) -> str:
    """Normalise une couleur avec majuscule initiale."""
    return couleur.capitalize()

# Ajout de l'argument 'taille' avec la valeur par défaut du config
def valider_combinaison(essai: list[str], taille: int = TAILLE_COMBINAISON) -> bool:
    """Retourne True si la combinaison est valide pour la taille donnée."""
    
    # Utilisation de la variable locale 'taille' au lieu de la constante
    if len(essai) != taille:
        return False

    couleurs_normalisees = [_normaliser_couleur(c) for c in COULEURS_VALIQUES]
    essai_normalise = [_normaliser_couleur(c) for c in essai]
    return all(couleur in couleurs_normalisees for couleur in essai_normalise)