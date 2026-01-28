"""
Tests pour le module interface (fonctions d'IO du jeu).
"""

import io

from mastermind.interface import (
    afficher_erreur_combinaison,
    afficher_message_defaite,
    afficher_message_victoire,
    afficher_resultat,
    afficher_tours_restants,
    demander_combinaison,
    demander_parametres_jeu,
)


def test_demander_parametres_custom():
    """Test si le menu capture bien les choix utilisateurs (ex: 4 pions, 20 tours)."""
    input_file = io.StringIO("4\n20\n")
    output_file = io.StringIO()
    
    taille, tours = demander_parametres_jeu(input_file=input_file, output_file=output_file)
    
    assert taille == 4
    assert tours == 20

def test_demander_parametres_defaut():
    """Test si le menu renvoie les défauts quand on tape Entrée vide."""
    input_file = io.StringIO("\n\n")
    output_file = io.StringIO()
    
    taille, tours = demander_parametres_jeu(input_file=input_file, output_file=output_file)
    
    # On vérifie qu'on récupère les valeurs par défaut
    assert taille == 5
    assert tours == 10


def test_demander_combinaison_valide():
    input_file = io.StringIO("Rouge Bleu Jaune Vert Orange\n")
    output_file = io.StringIO()
    resultat = demander_combinaison(taille=5, input_file=input_file, output_file=output_file)
    assert resultat == ["Rouge", "Bleu", "Jaune", "Vert", "Orange"]


def test_demander_combinaison_avec_espaces():
    input_file = io.StringIO("  Rouge   Bleu  Jaune  Vert  Orange  \n")
    output_file = io.StringIO()
    resultat = demander_combinaison(taille=5, input_file=input_file, output_file=output_file)
    assert resultat == ["Rouge", "Bleu", "Jaune", "Vert", "Orange"]


def test_afficher_resultat():
    output_file = io.StringIO()
    afficher_resultat(2, 1, output_file)
    assert "Résultat : 2 bien placé(s), 1 mal placé(s)." in output_file.getvalue()


def test_afficher_message_victoire():
    output_file = io.StringIO()
    afficher_message_victoire(output_file)
    assert "Bravo ! Tu as trouvé la combinaison secrète !" in output_file.getvalue()


def test_afficher_message_defaite():
    output_file = io.StringIO()
    secret = ["Rouge", "Bleu", "Jaune", "Vert", "Orange"]
    afficher_message_defaite(secret, output_file)
    out = output_file.getvalue()
    assert "Dommage" in out
    assert "Rouge, Bleu, Jaune, Vert, Orange" in out


def test_afficher_tours_restants():
    output_file = io.StringIO()
    afficher_tours_restants(5, output_file)
    assert "Il te reste 5 tentative(s)." in output_file.getvalue()


def test_afficher_erreur_combinaison():
    output_file = io.StringIO()
    afficher_erreur_combinaison(taille=8, output_file=output_file)
    out = output_file.getvalue().lower()
    
    assert "invalide" in out
    assert "8 couleurs" in out or "8" in out