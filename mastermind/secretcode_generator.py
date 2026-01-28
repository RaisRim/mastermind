"""Generation de codes secrets aleatoires."""

import random

from mastermind.config import COULEURS_VALIQUES, TAILLE_COMBINAISON

def generer_code_secret(taille: int = TAILLE_COMBINAISON) -> list[str]:
    """Genere un code secret aleatoire de 'taille' couleurs."""
    
    return random.choices(COULEURS_VALIQUES, k=taille)