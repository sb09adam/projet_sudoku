
# Projet Sudoku - Version 1.0

## Présentation

Ce projet est un solveur de Sudoku développé en Python.

Il utilise un algorithme de retour sur trace amélioré
(Backtracking) avec l'heuristique MRV.

## Fonctionnalités

- Représentation d'une grille sous forme de liste de listes.
- Vérification des règles du Sudoku.
- Affichage dans la console.
- Résolution automatique.
- Sélection de la case ayant le moins de candidats.
- Comptage des appels récursifs.

## Architecture

- grille.py : représentation et validation.
- affichage.py : affichage de la grille.
- solveurs/retour_trace.py : algorithme de résolution.
- main.py : programme principal.
- tests.py : tests automatiques.

## Installation

Python 3 doit être installé.

Aucune bibliothèque externe n'est nécessaire.

## Utilisation

Pour lancer le solveur :

    python main.py

Pour lancer les tests :

    python tests.py

## Convention

Le chiffre 0 représente une case vide.

## Version

V1.0
