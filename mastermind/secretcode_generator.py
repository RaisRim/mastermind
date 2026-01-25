"""Generation de codes secrets aleatoires."""

import random

COULEURS_VALIQUES = ["Rouge", "Bleu", "Jaune", "Vert", "Orange", "Violet", "Blanc", "Rose"]

def generer_code_secret() -> list[str]:
    """Genere un code secret aleatoire de 5 couleurs."""
    # Tirer 5 éléments avec remise
    return random.choices(COULEURS_VALIQUES, k=5)