from mastermind.validation import valider_combinaison


def test_longueur_incorrecte():
    """Doit rejeter si la longueur ne correspond pas à la valeur par défaut (5)."""
    assert valider_combinaison(["Rouge", "Bleu", "Jaune", "Vert"]) is False
    assert valider_combinaison(["Rouge"] * 6) is False

def test_couleur_inconnue():
    """Doit rejeter si une couleur n'existe pas."""
    assert valider_combinaison(["Rouge", "Bleu", "Jaune", "Vert", "lol"]) is False

def test_combinaison_valide():
    """Doit accepter une combinaison parfaite de 5 couleurs (défaut)."""
    assert valider_combinaison(["Rouge", "Jaune", "Bleu", "Vert", "Orange"]) is True

def test_combinaison_minuscules():
    """Doit accepter une combinaison avec couleurs en minuscules."""
    assert valider_combinaison(["rouge", "bleu", "jaune", "vert", "orange"]) is True

def test_taille_personnalisee():
    """Doit valider correctement selon la taille demandée dynamiquement."""
    
    combinaison_courte = ["Rouge", "Bleu", "Jaune", "Vert"]
    assert valider_combinaison(combinaison_courte, taille=4) is True
    
    combinaison_standard = ["Rouge", "Bleu", "Jaune", "Vert", "Orange"]
    assert valider_combinaison(combinaison_standard, taille=4) is False

    combinaison_longue = ["Rouge", "Bleu", "Jaune", "Vert", "Orange", "Blanc"]
    assert valider_combinaison(combinaison_longue, taille=6) is True
