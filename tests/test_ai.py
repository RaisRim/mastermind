import unittest
from mastermind.ai_solver import resoudre_mastermind
from mastermind.validation import COULEURS_VALIQUES

class TestIntelligenceArtificielle(unittest.TestCase):

    def test_resolution_standard(self):
        """Test sur un code secret varié classique."""
        secret = ["Rouge", "Bleu", "Vert", "Jaune", "Orange"]
        
        succes, nb_tours, historique = resoudre_mastermind(secret)
        
        # Assertions (Ce qu'on vérifie)
        self.assertTrue(succes, "L'IA aurait dû trouver le code secret.")
        self.assertLessEqual(nb_tours, 10, f"L'IA a mis trop de temps ({nb_tours} tours > 10).")
        print(f"\n[Test Standard] Trouvé en {nb_tours} tours.")

    def test_cas_repetitif(self):
        """Test sur un code avec répétition (ex: Tout Rouge)."""
        # On prend la première couleur disponible
        c = COULEURS_VALIQUES[0] 
        secret = [c, c, c, c, c] # Ex: ["Rouge", "Rouge", "Rouge", "Rouge", "Rouge"]
        
        succes, nb_tours, _ = resoudre_mastermind(secret)
        
        self.assertTrue(succes, "L'IA a échoué sur un code unicolore.")
        self.assertLessEqual(nb_tours, 10)
        print(f"[Test Difficile] Trouvé en {nb_tours} tours.")

if __name__ == '__main__':
    unittest.main()