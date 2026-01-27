from mastermind.validation import valider_combinaison


def test_longueur_incorrecte():
    """Doit rejeter si la longueur n'est pas de 5"""
    # assert False check
    assert valider_combinaison(["Rouge", "Bleu", "Jaune", "Vert"]) is False
    assert valider_combinaison(["Rouge"] * 6) is False

def test_couleur_inconnue():
    """Doit rejeter si une couleur n'existe pas"""
    assert valider_combinaison(["Rouge", "Bleu", "Jaune", "Vert", "lol"]) is False

def test_combinaison_valide():
    """Doit accepter une combinaison parfaite de 5 couleurs"""
    assert valider_combinaison(["Rouge", "Jaune", "Bleu", "Vert", "Orange"]) is True

def test_combinaison_minuscules():
    """Doit accepter une combinaison avec couleurs en minuscules"""
    assert valider_combinaison(["rouge", "bleu", "jaune", "vert", "orange"]) is True