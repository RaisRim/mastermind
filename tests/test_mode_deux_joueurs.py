import io

from mastermind.config import NB_TOURS_MAX
from mastermind.mode_deux_joueurs import jouer_deux_joueurs


def test_victoire_joueur2():
    inputs = [
        "Rouge Bleu Jaune Vert Orange",
        "o",
        "",
        "Rouge Bleu Jaune Vert Orange",
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()

    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True


def test_code_secret_invalide_redemande():
    inputs = [
        "Rouge Bleu",
        "Rouge Bleu Jaune Vert Orange",
        "o",
        "",
        "Rouge Bleu Jaune Vert Orange",
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()

    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True
    assert "Combinaison invalide" in output_file.getvalue()


def test_defaite_joueur2():
    inputs = ["Rouge Bleu Jaune Vert Orange", "o", ""]
    mauvais_essai = "Bleu Rouge Jaune Vert Orange"
    inputs += [mauvais_essai] * NB_TOURS_MAX

    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()

    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is False


def test_essai_invalide_redemande():
    inputs = [
        "Rouge Bleu Jaune Vert Orange",
        "o",
        "",
        "Rouge Bleu",
        "Rouge Bleu Jaune Vert Orange",
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()

    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True


def test_confirmation_refusee_redemande():
    inputs = [
        "Rouge Bleu Jaune Vert Orange",
        "n",
        "Rouge Bleu Jaune Vert Orange",
        "o",
        "",
        "Rouge Bleu Jaune Vert Orange",
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()

    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True
    assert "Vous devez répondre 'o' pour valider" in output_file.getvalue()


def test_victoire_dernier_tour():
    inputs = ["Rouge Bleu Jaune Vert Orange", "o", ""]
    mauvais_essai = "Bleu Rouge Jaune Vert Orange"
    inputs += [mauvais_essai] * (NB_TOURS_MAX - 1)
    inputs.append("Rouge Bleu Jaune Vert Orange")

    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()

    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True


def test_plusieurs_essais_invalides():
    inputs = [
        "Rouge Bleu Jaune Vert Orange",
        "o",
        "",
        "Rouge",
        "Bleu",
        "Rouge Bleu Jaune Vert Orange",
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()

    res = jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert res is True
    assert output_file.getvalue().count("Combinaison invalide") == 2


def test_message_transition_affiche():
    inputs = ["Rouge Bleu Jaune Vert Orange", "o", "", "Rouge Bleu Jaune Vert Orange"]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()

    jouer_deux_joueurs(input_file=input_file, output_file=output_file)
    assert "Joueur 2 : Appuyez sur ENTRÉE" in output_file.getvalue()

# --- AJOUTS POUR LA CONFIGURATION DYNAMIQUE ---

def test_deux_joueurs_taille_personnalisee():
    """Vérifie que le mode 2 joueurs fonctionne avec 4 couleurs."""
    inputs = [
        "Rouge Bleu Rouge Bleu",        # Secret J1 (4 couleurs)
        "o",                            # Confirmation J1
        "",                             # Transition ("Appuyez sur Entrée")
        "Rouge Bleu Rouge Bleu"         # Essai J2 (Gagnant)
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()
    
    # On lance la partie en précisant taille=4
    res = jouer_deux_joueurs(taille=4, input_file=input_file, output_file=output_file)
    
    assert res is True
    # On vérifie que le message demandait bien 4 couleurs
    assert "de 4 couleurs" in output_file.getvalue()


def test_deux_joueurs_tours_reduits():
    """Vérifie que la limite de tours personnalisée (ex: 2 tours) s'applique."""
    inputs = [
        "Rouge Bleu Jaune Vert Orange",
        "o",                           
        "",                            
        "Bleu Rouge Jaune Vert Orange",
        "Bleu Rouge Jaune Vert Orange"
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()
    
    # On lance avec seulement 2 tours max
    res = jouer_deux_joueurs(max_tours=2, input_file=input_file, output_file=output_file)
    
    assert res is False
    assert "Dommage" in output_file.getvalue()