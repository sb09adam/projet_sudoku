
"""
Module retour_trace.py

Résolution d'un Sudoku par retour sur trace amélioré.
Utilise l'heuristique MRV : Minimum Remaining Values.
"""

from grille import est_possible, est_grille_valide
from copy import deepcopy


# Compteur du nombre d'appels récursifs
appels_recursifs = 0


def obtenir_candidats(grille, ligne, colonne):
    """Retourne tous les chiffres possibles dans une case vide."""

    candidats = []

    for chiffre in range(1, 10):
        if est_possible(grille, ligne, colonne, chiffre):
            candidats.append(chiffre)

    return candidats


def trouver_meilleure_case(grille):
    """
    Cherche la case vide possédant le moins de candidats.

    Retourne (ligne, colonne, candidats).
    Retourne None si aucune case vide n'existe.
    """

    meilleure_case = None
    minimum = 10

    for i in range(9):
        for j in range(9):

            if grille[i][j] == 0:

                candidats = obtenir_candidats(grille, i, j)

                # Une case sans candidat signifie une impasse.
                if len(candidats) == 0:
                    return (i, j, [])

                if len(candidats) < minimum:
                    minimum = len(candidats)
                    meilleure_case = (i, j, candidats)

                    # Impossible de trouver moins d'un candidat.
                    if minimum == 1:
                        return meilleure_case

    return meilleure_case


def resoudre_recursivement(grille):
    """Résout la grille en utilisant le retour sur trace et MRV."""

    global appels_recursifs
    appels_recursifs += 1

    # Sélection de la meilleure case vide.
    resultat = trouver_meilleure_case(grille)

    # Aucune case vide : le Sudoku est terminé.
    if resultat is None:
        return True

    ligne, colonne, candidats = resultat

    # Aucun candidat : il faut revenir en arrière.
    if not candidats:
        return False

    # Essai de chaque candidat.
    for chiffre in candidats:

        grille[ligne][colonne] = chiffre

        if resoudre_recursivement(grille):
            return True

        # Échec : on annule le choix.
        grille[ligne][colonne] = 0

    return False


def resoudre(grille):
    """
    Résout une grille de Sudoku.

    Retourne une nouvelle grille résolue ou None
    si la grille est invalide ou insoluble.
    """

    global appels_recursifs
    appels_recursifs = 0

    if not est_grille_valide(grille):
        return None

    # On copie la grille pour préserver l'originale.
    copie = deepcopy(grille)

    if resoudre_recursivement(copie):
        return copie

    return None
