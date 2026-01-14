import unittest
from mastermind.mastermind_game import evaluer_combinaison

class TestMastermindEvaluation(unittest.TestCase):
    def test_evaluation_simple(self):
        # Scénario de test simple: une couleur correcte à la bonne position et une couleur incorrecte.
        secret = ["Rouge", "Bleu"]
        essai = ["Rouge", "Vert"]
        
        resultat = evaluer_combinaison(secret, essai)
        
        # Vérifie que le résultat est bien (1, 0)
        self.assertEqual(resultat, (1, 0))

if __name__ == '__main__':
    unittest.main()