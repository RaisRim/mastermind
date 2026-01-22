import pytest
from mastermind.ai_solver import resoudre_mastermind
from mastermind.validation import COULEURS_VALIQUES 

def test_resolution_standard():
    """Test sur un code secret varié."""
    secret = ["Rouge", "Bleu", "Vert", "Jaune", "Orange"]
    
    succes, nb_tours, historique = resoudre_mastermind(secret)
    
    assert succes is True, "L'IA aurait dû trouver le code secret."
    assert nb_tours <= 10, f"L'IA a mis trop de temps ({nb_tours} tours > 10)."
    
def test_cas_repetitif():
    """Test sur un code avec répétition (ex: Tout Rouge)."""
    c = COULEURS_VALIQUES[0] 
    secret = [c, c, c, c, c]
    
    succes, nb_tours, _ = resoudre_mastermind(secret)
    
    assert succes is True, "L'IA a échoué sur un code unicolore."
    assert nb_tours <= 10, f"L'IA a mis trop de temps ({nb_tours} tours)."