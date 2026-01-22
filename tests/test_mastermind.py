import pytest
from mastermind.mastermind_game import evaluer_combinaison

def test_evaluation_simple():
    # Scénario de test simple: une couleur correcte à la bonne position et une couleur incorrecte.
    secret = ["Rouge", "Bleu"]
    essai = ["Rouge", "Vert"]
    
    resultat = evaluer_combinaison(secret, essai)
    
    # Vérifie que le résultat est bien (1, 0)
    assert resultat == (1, 0)