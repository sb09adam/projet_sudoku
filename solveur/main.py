print("MAIN.PY EST BIEN EXECUTE")
"""
Programme principal du projet Sudoku - V1.
"""

from affichage import afficher_grille
from grille import est_grille_valide
from solveur.retour_trace import resoudre
import solveur.retour_trace as solveur


# Grille d'exemple : 0 représente une case vide.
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


def main():
    """Exécute les différentes étapes du programme."""

    print("===== SOLVEUR DE SUDOKU V1 =====")

    print("\nGrille initiale :")
    afficher_grille(GRILLE_EXEMPLE)

    print("\nRésolution en cours...")

    solution = resoudre(GRILLE_EXEMPLE)

    if solution is None:
        print("Aucune solution trouvée.")
    else:
        print("\nSudoku résolu :")
        afficher_grille(solution)

    print(
        "\nNombre d'appels récursifs :",
        solveur.appels_recursifs
    )


if __name__ == "__main__":
    main()
