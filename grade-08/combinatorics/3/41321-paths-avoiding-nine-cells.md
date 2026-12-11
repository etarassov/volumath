---
id: "41321"
title: "Traverser une grille 9 × 9 en évitant neuf cases"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, chemins, quadrillage, tableau, triangle-de-pascal]
adapted_from: null
see_also: ["0155", "41311", "41304"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79614 ; Московская математическая олимпиада, 1992, 9 класс, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=79614"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/79614.html"
---

## Statement

Dans une grille de $9 \times 9$ cases, on a marqué les $9$ cases situées à l'intersection des
lignes numéro $2$, $5$ et $8$ avec les colonnes numéro $2$, $5$ et $8$ (les lignes sont
numérotées à partir du bas, les colonnes à partir de la gauche). Elles sont grisées sur la
figure.

![Grille 9 × 9 dont neuf cases sont grisées, avec la case de départ D en bas à gauche et la case d'arrivée A en haut à droite](41321-figure-1.svg)

Un pion part de la case D en bas à gauche et doit arriver à la case A en haut à droite. À chaque
pas, il passe à la case voisine du dessus ou à la case voisine de droite, et il n'a pas le droit
d'entrer dans une case grisée.

Combien de chemins différents le pion peut-il suivre ?

## Hints

1. Combien de chemins mènent à une case de la première ligne ? De la première colonne ?
2. Pour arriver dans une case, le pion vient soit de la case du dessous, soit de la case de
   gauche. Comment en déduire le nombre de chemins qui mènent à cette case ?
3. Écris dans chaque case le nombre de chemins qui y mènent, ligne par ligne en partant du bas.
   Dans une case grisée, écris $0$.

## Solution

Notons $N(c)$ le nombre de chemins qui vont de D jusqu'à la case $c$.

Pour entrer dans une case blanche $c$ (autre que D), le pion arrive soit par la case du dessous,
soit par la case de gauche, et ces deux sortes de chemins sont différentes. Donc

$$N(c) = N(\text{case du dessous}) + N(\text{case de gauche}),$$

en comptant $0$ pour une case qui n'existe pas (hors de la grille) et pour une case grisée, où
aucun chemin ne passe. On part de $N(\text{D}) = 1$ et on remplit la grille ligne par ligne, de
bas en haut et de gauche à droite. On obtient (la ligne du haut est écrite en premier) :

| | | | | | | | | |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 8 | 39 | 39 | 114 | 339 | 339 | **678** |
| 1 | 0 | 7 | 31 | 0 | 75 | 225 | 0 | 339 |
| 1 | 2 | 7 | 24 | 41 | 75 | 150 | 225 | 339 |
| 1 | 1 | 5 | 17 | 17 | 34 | 75 | 75 | 114 |
| 1 | 0 | 4 | 12 | 0 | 17 | 41 | 0 | 39 |
| 1 | 2 | 4 | 8 | 12 | 17 | 24 | 31 | 39 |
| 1 | 1 | 2 | 4 | 4 | 5 | 7 | 7 | 8 |
| 1 | 0 | 1 | 2 | 0 | 1 | 2 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Par exemple, dans la deuxième ligne en partant du bas, la case de la colonne $3$ reçoit
$1 + 0 = 1$ (la case de gauche est grisée), et dans la troisième ligne, la case de la colonne $2$
reçoit $0 + 1 = 1$ (la case du dessous est grisée).

**Le pion a $678$ chemins possibles.**

## Going further

Sans les cases grisées, la même règle remplit la grille avec le triangle de Pascal, et le nombre
de chemins de D à A serait $\binom{16}{8} = 12\,870$ : un chemin compte $16$ pas, dont $8$ vers
le haut, et il suffit de choisir lesquels.
