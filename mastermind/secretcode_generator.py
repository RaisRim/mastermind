"""Generation de codes secrets aleatoires."""

import random

from mastermind.config import COULEURS_VALIQUES, TAILLE_COMBINAISON


def generer_code_secret() -> list[str]:
    """Genere un code secret aleatoire de 5 couleurs."""
    # Tirer 5 éléments avec remise
    return random.choices(COULEURS_VALIQUES, k=TAILLE_COMBINAISON)