import io
import json
import os

import pytest

from mastermind.scores import afficher_hall_of_fame, ajouter_score, charger_scores


@pytest.fixture
def mock_scores_file(tmp_path, monkeypatch):
    d = tmp_path / "data"
    d.mkdir()
    p = d / "test_hall_of_fame.json"
    monkeypatch.setattr("mastermind.scores.FICHIER_SCORES", str(p))
    yield p

def test_charger_scores_empty(mock_scores_file):
    scores = charger_scores()
    assert scores == []
    assert not os.path.exists(mock_scores_file)

def test_sort_order_ascending(mock_scores_file):
    ajouter_score("Rim", 9)
    ajouter_score("Taha", 2)
    ajouter_score("Alice", 5)
    scores = charger_scores()
    assert len(scores) == 3
    assert scores[0]["nom"] == "Taha"
    assert scores[0]["essais"] == 2
    assert scores[1]["nom"] == "Alice"
    assert scores[1]["essais"] == 5
    assert scores[2]["nom"] == "Rim"
    assert scores[2]["essais"] == 9

def test_limit_top_10(mock_scores_file):
    names = ["Taha", "Rim", "Alice"] * 6
    for i in range(15, 0, -1):
        ajouter_score(names[i-1], i)
    scores = charger_scores()
    assert len(scores) == 10
    assert scores[0]["essais"] == 1
    assert scores[-1]["essais"] == 10
    all_essais = [s["essais"] for s in scores]
    assert 15 not in all_essais

def test_persistence(mock_scores_file):
    ajouter_score("Alice", 3)
    with open(mock_scores_file, encoding="utf-8") as f:
        data = json.load(f)
    assert len(data) == 1
    assert data[0]["nom"] == "Alice"
    assert data[0]["essais"] == 3
    assert data[0]["taille"] == 5 

def test_charger_scores_invalid_json(mock_scores_file):
    mock_scores_file.write_text("invalid json content")
    scores = charger_scores()
    assert scores == []

def test_charger_scores_oserror(mock_scores_file, monkeypatch):
    mock_scores_file.write_text('[]')
    def mock_open(*args, **kwargs):
        raise OSError("Permission denied")
    monkeypatch.setattr("builtins.open", mock_open)
    scores = charger_scores()
    assert scores == []

def test_ajouter_score_oserror(mock_scores_file, monkeypatch):
    def mock_open(*args, **kwargs):
        raise OSError("Permission denied")
    monkeypatch.setattr("builtins.open", mock_open)
    ajouter_score("Taha", 5)

def test_afficher_hall_of_fame_empty(mock_scores_file):
    output = io.StringIO()
    afficher_hall_of_fame(output_file=output)
    output_str = output.getvalue()
    assert "HALL OF FAME" in output_str
    assert "No records found." in output_str

def test_afficher_hall_of_fame_with_scores(mock_scores_file):
    ajouter_score("Taha", 3)
    ajouter_score("Rim", 5)
    ajouter_score("Alice", 2)
    output = io.StringIO()
    afficher_hall_of_fame(output_file=output)
    output_str = output.getvalue()
    assert "HALL OF FAME" in output_str
    assert "Taha" in output_str
    assert "Rim" in output_str
    assert "Alice" in output_str
    assert "Rank" in output_str
    assert "Name" in output_str
    assert "Tries" in output_str
    assert "Size" in output_str

def test_ajouter_score_custom_taille(mock_scores_file):
    """Vérifie que la taille personnalisée est bien enregistrée."""
    # On ajoute un score sur une partie de 8 couleurs
    ajouter_score("ProPlayer", 4, taille=8)
    
    scores = charger_scores()
    assert len(scores) == 1
    assert scores[0]["nom"] == "ProPlayer"
    assert scores[0]["essais"] == 4
    assert scores[0]["taille"] == 8