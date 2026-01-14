import unittest
from mastermind.validation import valider_combinaison

class TestValidationSaisie(unittest.TestCase):
    
    def test_longueur_incorrecte(self):
        """Doit rejeter si la longueur n'est pas de 5"""
        self.assertFalse(valider_combinaison(["Rouge", "Bleu", "Jaune", "Vert"]))
        self.assertFalse(valider_combinaison(["Rouge"] * 6))

    def test_couleur_inconnue(self):
        """Doit rejeter si une couleur n'existe pas"""
        self.assertFalse(valider_combinaison(["Rouge", "Bleu", "Jaune", "Vert", "lol"]))

    def test_combinaison_valide(self):
        """Doit accepter une combinaison parfaite de 5 couleurs"""
        self.assertTrue(valider_combinaison(["Rouge", "Jaune", "Bleu", "Vert", "Orange"]))

if __name__ == '__main__':
    unittest.main()