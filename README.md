
# Projet Sudoku – Solveur automatique - NSI

## 1. Présentation du projet

Ce projet consiste à développer un solveur automatique de Sudoku en Python.

L'objectif est de résoudre une grille de Sudoku 9×9 en utilisant un algorithme de retour sur trace (*Backtracking*), amélioré par l'heuristique MRV (*Minimum Remaining Values*).

## 2. Technologies utilisées

- **Langage :** Python 3
- **Gestion de versions :** Git
- **Hébergement du code :** GitHub

## 3. Récupération du projet

Pour récupérer le projet sur son ordinateur, ouvrir un terminal et exécuter :

```bash
git clone https://github.com/sb09adam/projet_sudoku.git
```

Entrer ensuite dans le dossier :

```bash
cd projet_sudoku 
```

## 4. Organisation des fichiers

```text
projet_sudoku/
│
├── affichage.py
├── grille.py
├── main.py
├── test.py
├── README.md
├── CARNET_DE_BORD.md
│
└── solveur/
    ├── __init__.py
    └── retour_trace.py
```

## 5. Lancement du programme

### Étape 1 : Ouvrir un terminal

Ouvrir le dossier du projet dans un terminal (CMD ou PowerShell).

### Étape 2 : Se placer dans le dossier du projet

```bash
cd chemin/vers/projet_sudoku
```

### Étape 3 : Lancer le solveur

Exécuter la commande :

```bash
python main.py
```

Le programme affiche la grille initiale, lance la résolution et affiche la grille complétée ainsi que le nombre d'appels récursifs.

## 6. Exécution des tests

Pour vérifier le fonctionnement du programme, exécuter :

```bash
python test.py
```

Les tests permettent de vérifier le comportement du solveur et la validité des solutions obtenues.

## 7. Principe algorithmique

Le solveur utilise deux mécanismes complémentaires :

- **Backtracking :** le programme essaie une valeur dans une case vide. Si cette valeur conduit à une impasse, il revient en arrière et essaie une autre possibilité.
- **MRV :** le programme choisit en priorité la case vide qui possède le moins de candidats possibles.

Cette combinaison permet de limiter les essais inutiles et d'améliorer l'efficacité de la résolution.

## 8. Gestion des versions

Le projet est suivi avec Git et hébergé sur GitHub.

La version stable 1.0 est identifiée par le tag `v1.0`.

Dépôt GitHub : https://github.com/sb09adam/projet_sudoku
