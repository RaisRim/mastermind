from mastermind.ai_solver import resoudre_mastermind
from mastermind.config import COULEURS_VALIQUES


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

def test_resolution_taille_variable():
    """L'IA doit s'adapter si on change la taille du code secret."""
    
    # Scénario 1 : Mastermind "Facile" (4 trous)
    secret_court = ["Rouge", "Bleu", "Rouge", "Bleu"]
    
    # IMPORTANT : On précise taille=4 pour que l'IA ne cherche pas 5 couleurs
    succes, nb_tours, _ = resoudre_mastermind(secret_court, taille=4)
    
    assert succes is True
    assert nb_tours <= 10
    
def test_resolution_speedrun():
    """L'IA doit respecter la limite de tours personnalisée."""
    secret = ["Rouge", "Vert", "Bleu", "Jaune", "Orange"]
    
    succes, nb_tours, _ = resoudre_mastermind(secret, max_tours=20)
    assert succes is True