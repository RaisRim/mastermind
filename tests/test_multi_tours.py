"""Tests pour le mode multi-tours."""



import io

from mastermind.multi_tours import (
    _afficher_fin_partie,
    _afficher_score,
    _demander_configuration_partie,
    _jouer_un_tour,
    jouer_multi_tours,
)


def test_afficher_score():

    """Test de l'affichage du score."""

    output_file = io.StringIO()

    _afficher_score(2, 1, output_file)

    output = output_file.getvalue()

    assert "Joueur 1 : 2 victoire(s)" in output
    assert "Joueur 2 : 1 victoire(s)" in output
    assert "SCORE ACTUEL" in output





def test_afficher_fin_partie_joueur1_gagne():

    """Test de l'affichage de fin de partie avec victoire du joueur 1."""

    output_file = io.StringIO()

    _afficher_fin_partie(3, 1, output_file)

    output = output_file.getvalue()

    assert "PARTIE TERMINEE" in output
    assert "Le Joueur 1 remporte la partie" in output





def test_afficher_fin_partie_joueur2_gagne():

    """Test de l'affichage de fin de partie avec victoire du joueur 2."""

    output_file = io.StringIO()

    _afficher_fin_partie(1, 3, output_file)

    output = output_file.getvalue()

    assert "Le Joueur 2 remporte la partie" in output





def test_afficher_fin_partie_match_nul():

    """Test de l'affichage de fin de partie avec match nul."""

    output_file = io.StringIO()

    _afficher_fin_partie(2, 2, output_file)

    output = output_file.getvalue()

    assert "Match nul" in output





def test_demander_configuration_nombre_tours():

    """Test de la demande de configuration avec nombre de tours."""

    input_file = io.StringIO("1\n4\n")

    output_file = io.StringIO()

    mode, valeur = _demander_configuration_partie(input_file, output_file)

    assert mode == 1

    assert valeur == 4

    assert "nombre de tours" in output_file.getvalue().lower()





def test_demander_configuration_nombre_tours_impair_arrondi():

    """Test que le nombre de tours impair est arrondi au pair supérieur."""

    input_file = io.StringIO("1\n3\n")

    output_file = io.StringIO()

    mode, valeur = _demander_configuration_partie(input_file, output_file)

    assert mode == 1
    assert valeur == 4  # 3 arrondi à 4
    assert "ajusté à 4" in output_file.getvalue() or "4" in output_file.getvalue()





def test_demander_configuration_nombre_victoires():

    """Test de la demande de configuration avec nombre de victoires."""

    input_file = io.StringIO("2\n5\n")

    output_file = io.StringIO()

    mode, valeur = _demander_configuration_partie(input_file, output_file)

    assert mode == 2
    assert valeur == 5
    assert "victoires" in output_file.getvalue().lower()





def test_demander_configuration_invalide_puis_valide():

    """Test de la gestion des entrées invalides puis valides."""

    input_file = io.StringIO("3\n1\n2\n")

    output_file = io.StringIO()

    mode, valeur = _demander_configuration_partie(input_file, output_file)
    assert mode == 1
    assert valeur == 2





def test_demander_configuration_nombre_negatif():

    """Test de la gestion des nombres négatifs."""

    input_file = io.StringIO("1\n-1\n4\n")

    output_file = io.StringIO()

    mode, valeur = _demander_configuration_partie(input_file, output_file)
    assert mode == 1
    assert valeur == 4





def test_jouer_un_tour_victoire():

    """Test d'un tour complet avec victoire du devineur."""

    inputs = [

        "Rouge Bleu Jaune Vert Orange",  # Code secret
        "o",  # Confirmation
        "",  # Appuyer sur Entrée
        "Rouge Bleu Jaune Vert Orange",  # Essai gagnant

    ]

    input_file = io.StringIO("\n".join(inputs) + "\n")

    output_file = io.StringIO()


    resultat = _jouer_un_tour(1, 2, input_file, output_file, taille=5, max_tours=10)
    assert resultat is True
    assert "Bravo" in output_file.getvalue()





def test_jouer_un_tour_defaite():
    """Test d'un tour complet avec défaite du devineur (test du paramètre max_tours)."""
    # On configure une partie avec 1 seule tentative autorisée
    inputs = ["Rouge Bleu Jaune Vert Orange", "o", ""]
    mauvais_essai = "Bleu Rouge Jaune Vert Orange"
    inputs += [mauvais_essai]  # Un seul essai suffit car max_tours=1
    
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()
    
    # On passe max_tours=1
    resultat = _jouer_un_tour(1, 2, input_file, output_file, taille=5, max_tours=1)
    assert resultat is False
    assert "Dommage" in output_file.getvalue()





def test_jouer_multi_tours_2_tours():

    """Test d'une partie multi-tours avec 2 tours."""

    inputs = [

        "1",  # Mode nombre de tours

        "2",  # 2 tours

        # Tour 1: Joueur 1 choisit, Joueur 2 devine

        "Rouge Bleu Jaune Vert Orange",  # Code secret

        "o",  # Confirmation

        "",  # Appuyer sur Entrée

        "Rouge Bleu Jaune Vert Orange",  # Essai gagnant

        "",  # Pause entre tours

        # Tour 2: Joueur 2 choisit, Joueur 1 devine

        "Bleu Rouge Vert Jaune Orange",  # Code secret

        "o",  # Confirmation

        "",  # Appuyer sur Entrée

        "Bleu Rouge Vert Jaune Orange",  # Essai gagnant

    ]

    input_file = io.StringIO("\n".join(inputs) + "\n")

    output_file = io.StringIO()

   

    jouer_multi_tours(input_file=input_file, output_file=output_file, taille=5, max_tours=10)

    output = output_file.getvalue()

    assert "PARTIE TERMINEE" in output

    assert "Joueur 1 : 1 victoire(s)" in output or "Joueur 2 : 1 victoire(s)" in output





def test_jouer_multi_tours_victoires():

    """Test d'une partie multi-tours avec condition de victoires."""

    inputs = [

        "2",  # Mode nombre de victoires

        "2",  # 2 victoires nécessaires

        # Tour 1: Joueur 1 choisit, Joueur 2 devine

        "Rouge Bleu Jaune Vert Orange",  # Code secret

        "o",  # Confirmation

        "",  # Appuyer sur Entrée

        "Rouge Bleu Jaune Vert Orange",  # Essai gagnant (J2 gagne)

        "",  # Pause entre tours

        # Tour 2: Joueur 2 choisit, Joueur 1 devine

        "Bleu Rouge Vert Jaune Orange",  # Code secret

        "o",  # Confirmation

        "",  # Appuyer sur Entrée

        "Bleu Rouge Vert Jaune Orange",  # Essai gagnant (J1 gagne)

        "",  # Pause entre tours

        # Tour 3: Joueur 1 choisit, Joueur 2 devine

        "Vert Jaune Orange Rouge Bleu",  # Code secret

        "o",  # Confirmation

        "",  # Appuyer sur Entrée

        "Vert Jaune Orange Rouge Bleu",  # Essai gagnant (J2 gagne, fin de partie)

    ]

    input_file = io.StringIO("\n".join(inputs) + "\n")

    output_file = io.StringIO()

   

    jouer_multi_tours(input_file=input_file, output_file=output_file, taille=5, max_tours=10)

    output = output_file.getvalue()

    assert "PARTIE TERMINEE" in output

    assert "Joueur 2 : 2 victoire(s)" in output





def test_jouer_multi_tours_alternance_roles():

    """Test que les rôles alternent correctement entre les tours."""

    inputs = [

        "1",  # Mode nombre de tours

        "2",  # 2 tours

        # Tour 1: Joueur 1 choisit, Joueur 2 devine

        "Rouge Bleu Jaune Vert Orange",

        "o",

        "",

        "Rouge Bleu Jaune Vert Orange",

        "",  # Pause

        # Tour 2: Joueur 2 choisit, Joueur 1 devine (alternance)

        "Bleu Rouge Vert Jaune Orange",

        "o",

        "",

        "Bleu Rouge Vert Jaune Orange",

    ]

    input_file = io.StringIO("\n".join(inputs) + "\n")

    output_file = io.StringIO()

   

    jouer_multi_tours(input_file=input_file, output_file=output_file, taille=5, max_tours=10)

    output = output_file.getvalue()

    # Vérifier que les deux tours ont été joués avec les bons rôles

    assert "Joueur 1 choisit" in output or "Joueur 1 : Définissez" in output

    assert "Joueur 2 choisit" in output or "Joueur 2 : Définissez" in output





def test_jouer_multi_tours_score_incremente():

    """Test que le score s'incrémente correctement."""

    inputs = [

        "1",  # Mode nombre de tours

        "2",  # 2 tours

        # Tour 1: Joueur 1 choisit, Joueur 2 devine et gagne

        "Rouge Bleu Jaune Vert Orange",

        "o",

        "",

        "Rouge Bleu Jaune Vert Orange",  # J2 gagne

        "",  # Pause

        # Tour 2: Joueur 2 choisit, Joueur 1 devine et gagne

        "Bleu Rouge Vert Jaune Orange",

        "o",

        "",

        "Bleu Rouge Vert Jaune Orange",  # J1 gagne

    ]

    input_file = io.StringIO("\n".join(inputs) + "\n")

    output_file = io.StringIO()

   

    jouer_multi_tours(input_file=input_file, output_file=output_file, taille=5, max_tours=10)

    output = output_file.getvalue()

    # Les deux joueurs devraient avoir 1 victoire chacun

    assert "Joueur 1 : 1 victoire(s)" in output

    assert "Joueur 2 : 1 victoire(s)" in output





def test_equite_nombre_tours_impair():

    """Test que l'arrondi au pair garantit l'équité des rôles."""

    # Test avec 3 tours (impair) qui doit être arrondi à 4

    inputs = [

        "1",  # Mode nombre de tours

        "3",  # 3 tours (sera arrondi à 4)

        # Tour 1: Joueur 1 choisit, Joueur 2 devine

        "Rouge Bleu Jaune Vert Orange",

        "o",

        "",

        "Rouge Bleu Jaune Vert Orange",  # J2 gagne

        "",  # Pause

        # Tour 2: Joueur 2 choisit, Joueur 1 devine

        "Bleu Rouge Vert Jaune Orange",

        "o",

        "",

        "Bleu Rouge Vert Jaune Orange",  # J1 gagne

        "",  # Pause

        # Tour 3: Joueur 1 choisit, Joueur 2 devine

        "Vert Jaune Orange Rouge Bleu",

        "o",

        "",

        "Vert Jaune Orange Rouge Bleu",  # J2 gagne

        "",  # Pause

        # Tour 4: Joueur 2 choisit, Joueur 1 devine (tour supplémentaire pour équité)

        "Jaune Orange Rouge Bleu Vert",

        "o",

        "",

        "Jaune Orange Rouge Bleu Vert",  # J1 gagne

    ]

    input_file = io.StringIO("\n".join(inputs) + "\n")

    output_file = io.StringIO()

   

    jouer_multi_tours(input_file=input_file, output_file=output_file, taille=5, max_tours=10)

    output = output_file.getvalue()

    # Vérifier que le message d'ajustement est affiché

    assert "ajusté à 4" in output or "4" in output

    # Vérifier que 4 tours ont été joués (chaque joueur a choisi 2 fois et deviné 2 fois)
    assert "Joueur 1 : 2 victoire(s)" in output
    assert "Joueur 2 : 2 victoire(s)" in output

def test_jouer_multi_tours_custom_taille():
    """Test avec une configuration personnalisée (taille 4)."""
    inputs = [
        "1",  # Mode nombre de tours
        "2",  # 2 tours
        # Tour 1: J1 définit (4 couleurs), J2 devine
        "Rouge Bleu Rouge Bleu",
        "o",
        "",
        "Rouge Bleu Rouge Bleu",
        "",
        # Tour 2: J2 définit (4 couleurs), J1 devine
        "Bleu Rouge Bleu Rouge",
        "o",
        "",
        "Bleu Rouge Bleu Rouge",
    ]
    input_file = io.StringIO("\n".join(inputs) + "\n")
    output_file = io.StringIO()

    # On appelle la fonction avec l'argument taille=4
    jouer_multi_tours(
        input_file=input_file, 
        output_file=output_file, 
        taille=4,
        max_tours=5
    )

    output = output_file.getvalue()
    assert "PARTIE TERMINEE" in output
    assert "victoire(s)" in output