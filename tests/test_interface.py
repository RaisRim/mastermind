"""
Tests pour le module interface (fonctions d'IO du jeu).
"""

import pytest
import io
from mastermind.interface import (
    demander_combinaison,
    afficher_resultat,
    afficher_message_victoire,
    afficher_message_defaite,
    afficher_tours_restants,
    afficher_erreur_combinaison,
)


def test_demander_combinaison_valide():
    input_file = io.StringIO("Rouge Bleu Jaune Vert Orange\n")
    output_file = io.StringIO()
    resultat = demander_combinaison(input_file=input_file, output_file=output_file)
    assert resultat == ["Rouge", "Bleu", "Jaune", "Vert", "Orange"]


def test_demander_combinaison_avec_espaces():
    input_file = io.StringIO("  Rouge   Bleu  Jaune  Vert  Orange  \n")
    output_file = io.StringIO()
    resultat = demander_combinaison(input_file=input_file, output_file=output_file)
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
    afficher_erreur_combinaison(output_file)
    out = output_file.getvalue().lower()
    assert "invalide" in out
