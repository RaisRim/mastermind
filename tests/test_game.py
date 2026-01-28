"""Tests pour le module __main__ (point d'entree principal du jeu)."""

import io

from mastermind.__main__ import choisir_mode, main


def test_choisir_mode_ordinateur():
    """Test la sélection du mode 1."""
    input_file = io.StringIO("1\n")
    output_file = io.StringIO()
    resultat = choisir_mode(input_file=input_file, output_file=output_file)
    assert resultat == "1"


def test_choisir_mode_deux_joueurs():
    """Test la sélection du mode 2."""
    input_file = io.StringIO("2\n")
    output_file = io.StringIO()
    resultat = choisir_mode(input_file=input_file, output_file=output_file)
    assert resultat == "2"


def test_choisir_mode_multi_tours():
    """Test la sélection du mode 3."""
    input_file = io.StringIO("3\n")
    output_file = io.StringIO()
    resultat = choisir_mode(input_file=input_file, output_file=output_file)
    assert resultat == "3"


def test_choisir_mode_invalide_puis_valide():
    """Test la gestion des entrées invalides."""
    input_file = io.StringIO("4\nabc\n1\n")
    output_file = io.StringIO()
    resultat = choisir_mode(input_file=input_file, output_file=output_file)
    assert resultat == "1"
    assert output_file.getvalue().count("Choix invalide") == 2


def test_main_lance_mode_ordinateur(monkeypatch):
    """Vérifie que main lance bien le mode ordinateur avec les bons paramètres."""
    
    monkeypatch.setattr("mastermind.__main__.choisir_mode", lambda: "1")
    
    monkeypatch.setattr("mastermind.__main__.demander_parametres_jeu", lambda: (4, 8))
    
    
    appel_enregistre = {}
    
    def mock_jeu(taille, max_tours):
        appel_enregistre["taille"] = taille
        appel_enregistre["max_tours"] = max_tours

    monkeypatch.setattr("mastermind.__main__.jouer_contre_ordinateur", mock_jeu)

    # 5. On lance main
    main()

    # 6. Vérifications
    assert appel_enregistre["taille"] == 4
    assert appel_enregistre["max_tours"] == 8


def test_main_lance_mode_deux_joueurs(monkeypatch):
    """Vérifie que main lance bien le mode deux joueurs."""
    
    # Simulation des choix utilisateur
    monkeypatch.setattr("mastermind.__main__.choisir_mode", lambda: "2")
    monkeypatch.setattr("mastermind.__main__.demander_parametres_jeu", lambda: (5, 12))
    
    appel_enregistre = {}

    def mock_jeu(taille, max_tours):
        appel_enregistre["taille"] = taille
        appel_enregistre["max_tours"] = max_tours

    monkeypatch.setattr("mastermind.__main__.jouer_deux_joueurs", mock_jeu)

    main()

    assert appel_enregistre["taille"] == 5
    assert appel_enregistre["max_tours"] == 12


def test_main_lance_mode_multi_tours(monkeypatch):
    """Vérifie que main lance bien le mode multi-tours."""
    
    # Simulation des choix utilisateur
    monkeypatch.setattr("mastermind.__main__.choisir_mode", lambda: "3")
    monkeypatch.setattr("mastermind.__main__.demander_parametres_jeu", lambda: (6, 10))
    
    appel_enregistre = {}

    def mock_jeu(taille, max_tours):
        appel_enregistre["taille"] = taille
        appel_enregistre["max_tours"] = max_tours

    monkeypatch.setattr("mastermind.__main__.jouer_multi_tours", mock_jeu)

    main()

    assert appel_enregistre["taille"] == 6
    assert appel_enregistre["max_tours"] == 10