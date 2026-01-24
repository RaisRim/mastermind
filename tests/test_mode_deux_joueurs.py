import io
import pytest
from mastermind.mode_deux_joueurs import jouer_deux_joueurs, NB_TOURS_MAX

def test_victoire_joueur2():
    inputs = [
        "Rouge Bleu Jaune Vert Orange", # Code secret
        "o",                            # Confirmation
        "",                             # Transition
        "Rouge Bleu Jaune Vert Orange"  # Essai gagnant
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()
    
    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True

def test_code_secret_invalide_redemande():
    inputs = [
        "Rouge Bleu",                   # Invalide
        "Rouge Bleu Jaune Vert Orange", # Valide
        "o",                            # Confirmation
        "",                             # Transition
        "Rouge Bleu Jaune Vert Orange"  # Essai gagnant
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()

    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True
    # On vérifie que le message d'erreur est apparu
    assert "Combinaison invalide" in output_file.getvalue()

def test_defaite_joueur2():
    # Secret + Confirm + Transition + NB_TOURS * Mauvais essais
    inputs = ["Rouge Bleu Jaune Vert Orange", "o", ""]
    mauvais_essai = "Bleu Rouge Jaune Vert Orange"
    inputs += [mauvais_essai] * NB_TOURS_MAX
    
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()
    
    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is False

def test_essai_invalide_redemande():
    # Secret + Confirm + Transition + Essai invalide + Essai gagnant
    inputs = [
        "Rouge Bleu Jaune Vert Orange",
        "o",
        "",
        "Rouge Bleu",                   # Invalide J2
        "Rouge Bleu Jaune Vert Orange"  # Valide J2
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()
    
    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True