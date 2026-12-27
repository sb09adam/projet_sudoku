
"""
Module tests.py

Tests automatiques du projet Sudoku V1.
"""

from grille import est_grille_valide
from solveur.retour_trace import resoudre


GRILLE_EXEMPLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

GRILLE_RESOLUE = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9]
]


def tester_grille_deja_resolue():
    """Vérifie qu'une grille résolue reste identique."""

    solution = resoudre(GRILLE_RESOLUE)

    assert solution == GRILLE_RESOLUE


def tester_grille_exemple():
    """Vérifie que le solveur résout la grille d'exemple."""

    grille_originale = [ligne[:] for ligne in GRILLE_EXEMPLE]

    solution = resoudre(GRILLE_EXEMPLE)

    assert solution is not None
    assert grille_originale == GRILLE_EXEMPLE


def tester_validite_solution():
    """Vérifie que la solution respecte les règles du Sudoku."""

    solution = resoudre(GRILLE_EXEMPLE)

    assert solution is not None
    assert est_grille_valide(solution)

    # Une grille résolue ne doit contenir aucun zéro.
    for ligne in solution:
        assert 0 not in ligne


def lancer_tests():
    """Exécute tous les tests et affiche le résultat."""

    tester_grille_deja_resolue()
    tester_grille_exemple()
    tester_validite_solution()

    print("Tous les tests sont réussis !")


if __name__ == "__main__":
    lancer_tests()
