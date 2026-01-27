"""
Tests pour le module mode_ordinateur.
"""

import io

from mastermind.config import NB_TOURS_MAX
from mastermind.mode_ordinateur import jouer_contre_ordinateur


def test_victoire_premiere_tentative():
    secret = ["Rouge", "Bleu", "Jaune", "Vert", "Orange"]
    input_file = io.StringIO("Rouge Bleu Jaune Vert Orange\n")
    output_file = io.StringIO()
    res = jouer_contre_ordinateur(secret=secret, input_file=input_file, output_file=output_file)
    assert res is True
    assert "Bravo" in output_file.getvalue()


def test_defaite_apres_tous_les_tours():
    secret = ["Rouge", "Bleu", "Jaune", "Vert", "Orange"]
    # L'utilisateur fait NB_TOURS_MAX fois la même mauvaise tentative
    mauvaises_entrees = "\n".join(["Bleu Rouge Jaune Vert Orange"] * NB_TOURS_MAX) + "\n"
    input_file = io.StringIO(mauvaises_entrees)
    output_file = io.StringIO()
    res = jouer_contre_ordinateur(secret=secret, input_file=input_file, output_file=output_file)
    assert res is False
    assert "Dommage" in output_file.getvalue()


def test_combinaison_invalide_redemande():
    secret = ["Rouge", "Bleu", "Jaune", "Vert", "Orange"]
    # Première tentative invalide (trop courte), puis bonne combinaison
    input_file = io.StringIO("Rouge Bleu\nRouge Bleu Jaune Vert Orange\n")
    output_file = io.StringIO()
    res = jouer_contre_ordinateur(secret=secret, input_file=input_file, output_file=output_file)
    assert res is True
    # On a au moins un message d'erreur pour la combinaison invalide
    assert "Combinaison invalide" in output_file.getvalue()


def test_victoire_apres_plusieurs_tentatives():
    secret = ["Rouge", "Bleu", "Jaune", "Vert", "Orange"]
    # Première tentative partiellement bonne, puis bonne combinaison
    input_file = io.StringIO("Bleu Rouge Jaune Vert Orange\nRouge Bleu Jaune Vert Orange\n")
    output_file = io.StringIO()
    res = jouer_contre_ordinateur(secret=secret, input_file=input_file, output_file=output_file)
    assert res is True
    assert "Bravo" in output_file.getvalue()
