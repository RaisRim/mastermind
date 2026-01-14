import unittest
from mastermind.game_status import a_gagne, a_perdu

class TestGameStatus(unittest.TestCase):
    
    def test_victoire(self):
        """Le joueur gagne s'il a 5 pions bien placés"""
        score_gagnant = (5, 0)
        score_non_gagnant = (4, 1)
        
        self.assertTrue(a_gagne(score_gagnant))
        self.assertFalse(a_gagne(score_non_gagnant))

    def test_defaite(self):
        """Le joueur perd s'il ne lui reste plus de tours"""
        self.assertTrue(a_perdu(0))  # 0 tours restants = Perdu
        self.assertFalse(a_perdu(1)) # 1 tour restant = Pas encore perdu
        self.assertFalse(a_perdu(10))

if __name__ == '__main__':
    unittest.main()