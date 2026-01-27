"""
Tests pour le module __main__ (point d'entree principal du jeu).
"""

import io

from mastermind.__main__ import choisir_mode


def test_choisir_mode_ordinateur():
    input_file = io.StringIO("1\n")
    output_file = io.StringIO()
    resultat = choisir_mode(input_file=input_file, output_file=output_file)
    assert resultat == "1"


def test_choisir_mode_deux_joueurs():
    input_file = io.StringIO("2\n")
    output_file = io.StringIO()
    resultat = choisir_mode(input_file=input_file, output_file=output_file)
    assert resultat == "2"


def test_choisir_mode_multi_tours():
    input_file = io.StringIO("3\n")
    output_file = io.StringIO()
    resultat = choisir_mode(input_file=input_file, output_file=output_file)
    assert resultat == "3"


def test_choisir_mode_invalide_puis_valide():
    input_file = io.StringIO("4\nabc\nxyz\n1\n")
    output_file = io.StringIO()
    resultat = choisir_mode(input_file=input_file, output_file=output_file)
    assert resultat == "1"
    assert output_file.getvalue().count("Choix invalide") == 3


def test_choisir_mode_avec_espaces():
    input_file = io.StringIO("\n \n  1  \n")
    output_file = io.StringIO()
    resultat = choisir_mode(input_file=input_file, output_file=output_file)
    assert resultat == "1"
