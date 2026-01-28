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
        assert couleur in COULEURS_VALIQUES

def test_taille_personnalisee_secret():
    """Le code secret doit pouvoir être généré avec une taille personnalisée."""
    
    # Cas 1 : Taille de 4
    secret_court = generer_code_secret(taille=4)
    assert len(secret_court) == 4
    
    # Cas 2 : Taille de 6
    secret_long = generer_code_secret(taille=6)
    assert len(secret_long) == 6