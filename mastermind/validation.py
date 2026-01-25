"""Validation des combinaisons."""


COULEURS_VALIQUES = ["Rouge", "Bleu", "Jaune", "Vert", "Orange", "Violet", "Blanc", "Rose"]

def valider_combinaison(essai: list[str]) -> bool:
    """Retourne True si la combinaison est valide."""
    if len(essai) != 5:
        return False

    return all(couleur in COULEURS_VALIQUES for couleur in essai)