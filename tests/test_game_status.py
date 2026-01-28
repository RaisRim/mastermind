from mastermind.game_status import a_gagne, a_perdu


def test_victoire():
    """Le joueur gagne s'il a 5 pions bien placés"""
    score_gagnant = (5, 0)
    score_non_gagnant = (4, 1)
    
    assert a_gagne(score_gagnant) is True
    assert a_gagne(score_non_gagnant) is False

def test_defaite():
    """Le joueur perd s'il ne lui reste plus de tours"""
    assert a_perdu(0) is True   # 0 tours restants = Perdu
    assert a_perdu(1) is False  # 1 tour restant = Pas encore perdu
    assert a_perdu(10) is False

def test_victoire_dynamique():
    """Vérifie la victoire avec une taille personnalisée (ex: 4 pions)."""
    
    assert a_gagne((4, 0), taille=4) is True
    
    assert a_gagne((4, 0), taille=5) is False