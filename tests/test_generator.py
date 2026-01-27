from mastermind.config import COULEURS_VALIQUES
from mastermind.secretcode_generator import generer_code_secret


def test_longueur_secret():
    """Le code secret généré doit avoir exactement 5 couleurs"""
    secret = generer_code_secret()
    
    # On vérifie la règle des 5 pions
    assert len(secret) == 5

def test_couleurs_valides():
    """Chaque couleur du code secret doit être une couleur valide"""
    secret = generer_code_secret()
    
    for couleur in secret:
        # assertIn(a, b) devient 'assert a in b'
        assert couleur in COULEURS_VALIQUES