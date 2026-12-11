---
id: "41605"
title: "Lire le mot MAISON dans un escalier de lettres"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, principe-multiplicatif, chemins, puissances-de-deux, reformulation]
adapted_from: null
see_also: []
same_as: ["0404"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35547 ; source citée : site web, sans autre précision. Le mot russe СТРОКА est remplacé par MAISON, de même longueur"
  url: "https://problems.ru/view_problem_details_new.php?id=35547"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35547.html"
---

## Statement

On a disposé des lettres dans un tableau, comme ci-dessous.

| | | | | | |
|:-:|:-:|:-:|:-:|:-:|:-:|
| M | A | I | S | O | N |
| A | I | S | O | N | |
| I | S | O | N | | |
| S | O | N | | | |
| O | N | | | | |
| N | | | | | |

On veut lire le mot MAISON en partant d'une case M et en passant chaque fois d'une case à sa
voisine **de droite** ou à sa voisine **du dessous**.

De combien de façons peut-on lire le mot MAISON ?

## Hints

1. Où peut-on commencer ?
2. Regarde les cases qui portent la même lettre : où sont-elles placées dans le tableau ?
3. À chaque pas, combien de choix as-tu ? Et ces choix mènent-ils toujours à la bonne lettre ?

## Solution

Il n'y a qu'un M, dans le coin en haut à gauche : la lecture commence forcément là.

Les cases qui portent une même lettre forment une diagonale du tableau : les A sont sur la
deuxième diagonale, les I sur la troisième, et ainsi de suite jusqu'aux N sur la sixième. Or
un pas vers la droite ou vers le bas fait toujours passer d'une diagonale à la suivante. Donc,
depuis n'importe quelle lettre du mot (sauf le N final), **les deux** déplacements mènent à la
lettre suivante du mot, et ils mènent à deux cases différentes.

Lire le mot revient donc à faire $5$ choix successifs (droite ou bas), chacun entre $2$
possibilités, et deux suites de choix différentes donnent deux lectures différentes. Le nombre
de lectures est

$$2 \times 2 \times 2 \times 2 \times 2 = 2^5 = 32 .$$

**On peut lire MAISON de $32$ façons.**

## Going further

Une lecture est entièrement décrite par un mot de $5$ lettres écrit avec D (droite) et B
(bas), par exemple DDBDB. Compter les lectures revient donc à compter ces mots : c'est le même
modèle que les suites de pile ou face, ou que les sous-ensembles d'un ensemble à $5$
éléments.

Combien de lectures se terminent sur le N de la première ligne ? Sur le N de la troisième
ligne ?
