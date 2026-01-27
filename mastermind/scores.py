"""Module pour gerer les scores et le Hall of Fame du jeu Mastermind."""
import json
import os
import sys
from typing import Any, cast

FICHIER_SCORES = "hall_of_fame.json"

def charger_scores() -> list[dict[str, Any]]:
    """Load the scores from the JSON file."""
    if not os.path.exists(FICHIER_SCORES):
        return []
    try:
        with open(FICHIER_SCORES, encoding="utf-8") as f:
            return cast(list[dict[str, Any]], json.load(f))
    except (OSError, json.JSONDecodeError):
        return []

def ajouter_score(nom_joueur: str, nb_essais: int) -> None:
    """Add a score and sort the list by number of tries."""
    scores = charger_scores()
    scores.append({
        "nom": nom_joueur,
        "essais": nb_essais
    })
    scores = sorted(scores, key=lambda x: x["essais"])
    scores = scores[:10]
    try:
        with open(FICHIER_SCORES, "w", encoding="utf-8") as f:
            json.dump(scores, f, indent=4, ensure_ascii=False)
    except OSError:
        pass

def afficher_hall_of_fame(output_file: Any = sys.stdout) -> None:
    """Display the Hall of Fame table."""
    scores = charger_scores()
    print("\n" + "=" * 40, file=output_file)
    print("HALL OF FAME ", file=output_file)
    print("=" * 40, file=output_file)
    if not scores:
        print("No records found.", file=output_file)
    else:
        print(f"{'Rank':<6} {'Name':<20} {'Tries':<10}", file=output_file)
        print("-" * 40, file=output_file)
        for i, score in enumerate(scores):
            valeur = score.get("essais", "?")
            print(f"{i+1:<6} {score['nom']:<20} {valeur:<10}", file=output_file)
    print("=" * 40 + "\n", file=output_file)