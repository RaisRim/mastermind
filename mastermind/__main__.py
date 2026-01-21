import sys
from mastermind.mode_ordinateur import jouer_contre_ordinateur
from mastermind.mode_deux_joueurs import jouer_deux_joueurs


def choisir_mode(input_file=sys.stdin, output_file=sys.stdout):

    print("=== Mastermind ===", file=output_file)
    print("Choisis un mode de jeu :", file=output_file)
    print("1. Jouer contre l'ordinateur", file=output_file)
    print("2. Deux joueurs", file=output_file)
    
    while True:
        print("> ", end="", file=output_file)
        choix = input_file.readline().strip()
        if choix in ['1', '2']:
            return choix
        print("Choix invalide. Tape 1 ou 2.", file=output_file)


def main():

    mode = choisir_mode()
    
    if mode == '1':
        jouer_contre_ordinateur()
    else:
        jouer_deux_joueurs()


if __name__ == "__main__":
    main()

