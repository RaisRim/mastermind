import unittest
from mastermind.secretcode_generator import generer_code_secret, COULEURS_VALIQUES

class TestSecretGenerator(unittest.TestCase):
    
    def test_longueur_secret(self):
        """Le code secret généré doit avoir exactement 5 couleurs"""
        secret = generer_code_secret()
        # On vérifie la règle des 5 pions
        self.assertEqual(len(secret), 5)

    def test_couleurs_valides(self):
        """Chaque couleur du code secret doit être une couleur valide"""
        secret = generer_code_secret()
        for couleur in secret:
            self.assertIn(couleur, COULEURS_VALIQUES)

if __name__ == '__main__':
    unittest.main()