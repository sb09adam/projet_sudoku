
"""
Module grille.py

Contient les fonctions permettant de représenter
et de vérifier une grille de Sudoku.
"""


def obtenir_ligne(grille, ligne):
    """Retourne les neuf valeurs de la ligne indiquée."""
    return grille[ligne]


def obtenir_colonne(grille, colonne):
    """Retourne les neuf valeurs de la colonne indiquée."""
    return [grille[i][colonne] for i in range(9)]


def obtenir_carre(grille, ligne, colonne):
    """Retourne les valeurs du carré 3x3 contenant la case."""

    debut_ligne = (ligne // 3) * 3
    debut_colonne = (colonne // 3) * 3

    valeurs = []

    for i in range(debut_ligne, debut_ligne + 3):
        for j in range(debut_colonne, debut_colonne + 3):
            valeurs.append(grille[i][j])

    return valeurs


def est_possible(grille, ligne, colonne, chiffre):
    """Indique si un chiffre peut être placé dans une case."""

    if grille[ligne][colonne] != 0:
        return False

    # Vérification de la ligne
    if chiffre in obtenir_ligne(grille, ligne):
        return False

    # Vérification de la colonne
    if chiffre in obtenir_colonne(grille, colonne):
        return False

    # Vérification du carré 3x3
    if chiffre in obtenir_carre(grille, ligne, colonne):
        return False

    return True


def est_grille_valide(grille):
    """Vérifie les dimensions, les valeurs et les règles du Sudoku."""

    if len(grille) != 9:
        return False

    for ligne in grille:
        if len(ligne) != 9:
            return False

        for chiffre in ligne:
            if type(chiffre) is not int or not 0 <= chiffre <= 9:
                return False

    # Vérification des doublons parmi les chiffres déjà placés
    for i in range(9):
        for j in range(9):
            chiffre = grille[i][j]

            if chiffre != 0:
                grille[i][j] = 0
                possible = est_possible(grille, i, j, chiffre)
                grille[i][j] = chiffre

                if not possible:
                    return False

    return True
