
"""
Module affichage.py

Contient les fonctions d'affichage de la grille.
"""


def afficher_grille(grille):
    """Affiche une grille de Sudoku avec des séparateurs 3x3."""

    separateur = "+-------+-------+-------+"

    print(separateur)

    for i in range(9):
        ligne = "|"

        for j in range(9):
            valeur = grille[i][j]

            if valeur == 0:
                symbole = "."
            else:
                symbole = str(valeur)

            ligne += " " + symbole

            if (j + 1) % 3 == 0:
                ligne += " |"

        print(ligne)

        if (i + 1) % 3 == 0:
            print(separateur)
