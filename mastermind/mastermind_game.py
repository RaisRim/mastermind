"""Logique de base du jeu Mastermind."""

from collections import Counter


def evaluer_combinaison(secret: list[str], essai: list[str]) -> tuple[int, int]:
    """Retourne le score d'une combinaison (bien_places, mal_places)."""
    # 1. Compter les bien placés
    bien_places = 0
    for s, e in zip(secret, essai, strict=True):
        if s == e:
            bien_places += 1

    # 2. Compter les couleurs communes
    compteur_secret = Counter(secret)
    compteur_essai = Counter(essai)
    
    intersection = compteur_secret & compteur_essai
    total_couleurs_communes = sum(intersection.values())

    # 3. Déduire les mal placés
    mal_places = total_couleurs_communes - bien_places

    return (bien_places, mal_places)