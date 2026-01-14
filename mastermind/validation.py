COULEURS_VALIQUES = ["Rouge", "Bleu", "Jaune", "Vert", "Orange", "Violet", "Blanc", "Rose"]

def valider_combinaison(essai):
    if len(essai) != 5:
        return False

    for couleur in essai:
        if couleur not in COULEURS_VALIQUES:
            return False

    return True