"""
Tests pour le module mode_deux_joueurs.
"""

import pytest
import io
from mastermind.mode_deux_joueurs import jouer_deux_joueurs, NB_TOURS_MAX


def test_victoire_joueur2():
    # Secret choisi par le joueur 1, puis attente (Entrée vide), puis essai gagnant
    input_file = io.StringIO("Rouge Bleu Jaune Vert Orange\n\nRouge Bleu Jaune Vert Orange\n")
    output_file = io.StringIO()
    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True
    assert "Bravo Joueur 2" in output_file.getvalue()


def test_code_secret_invalide_redemande():
    # Secret invalide (trop court), puis secret valide, puis attente, puis essai gagnant
    input_file = io.StringIO("Rouge Bleu\nRouge Bleu Jaune Vert Orange\n\nRouge Bleu Jaune Vert Orange\n")
    output_file = io.StringIO()
    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True
    assert "Combinaison invalide" in output_file.getvalue()


def test_defaite_joueur2():
    # Secret valide, puis attente, puis NB_TOURS_MAX essais faux
    lignes = ["Rouge Bleu Jaune Vert Orange", ""]  # secret + attente
    lignes += ["Bleu Rouge Jaune Vert Orange"] * NB_TOURS_MAX
    input_file = io.StringIO("\n".join(lignes) + "\n")
    output_file = io.StringIO()
    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is False
    assert "Dommage Joueur 2" in output_file.getvalue()


def test_essai_invalide_redemande():
    # Secret valide, attente, essai invalide puis essai gagnant
    input_file = io.StringIO("Rouge Bleu Jaune Vert Orange\n\nRouge Bleu\nRouge Bleu Jaune Vert Orange\n")
    output_file = io.StringIO()
    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True
    assert "Combinaison invalide" in output_file.getvalue()
