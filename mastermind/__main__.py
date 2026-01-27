"""Point d'entree principal du jeu Mastermind."""

import sys
from typing import Any

from mastermind.mode_deux_joueurs import jouer_deux_joueurs
from mastermind.mode_ordinateur import jouer_contre_ordinateur
from mastermind.multi_tours import jouer_multi_tours


def choisir_mode(input_file: Any = sys.stdin, output_file: Any = sys.stdout) -> str:
    """Demande au joueur de choisir un mode de jeu."""
    print("=== Mastermind ===", file=output_file)
    print("Choisis un mode de jeu :", file=output_file)
    print("1. Jouer contre l'ordinateur", file=output_file)
    print("2. Deux joueurs", file=output_file)
    print("3. Multi-tours (alternance des rôles avec score)", file=output_file)
    
    while True:
        print("> ", end="", file=output_file)
        choix: str = input_file.readline().strip()
        if choix in ['1', '2', '3']:
            return choix
        print("Choix invalide. Tape 1, 2 ou 3.", file=output_file)


def main() -> None:
    """Lance le jeu Mastermind."""
    mode = choisir_mode()
    
    if mode == '1':
        jouer_contre_ordinateur()
    elif mode == '2':
        jouer_deux_joueurs()
    else:
        jouer_multi_tours()


if __name__ == "__main__":
    main()

