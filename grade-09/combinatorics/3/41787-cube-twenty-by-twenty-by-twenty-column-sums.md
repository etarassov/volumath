---
id: "41787"
title: "Un cube de côté 20 dont tous les « bâtonnets » ont pour somme 1"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [double-comptage, somme, cube, denombrement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98400 ; Турнир городов, XX турнир (1998/1999), осенний тур, тренировочный вариант, 8-9 класс, задача 1 (автор А. Я. Канель-Белов) ; variante : 107636 (côté 10, sommes nulles, un nombre 1)"
  url: "https://problems.ru/view_problem_details_new.php?id=98400"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98400.html"
---

## Statement

Un cube de côté $20$ est découpé en $8000$ petits cubes de côté $1$, et on écrit un nombre dans chaque petit cube. On sait que, dans chaque « bâtonnet » de $20$ petits cubes parallèle à une arête du cube (dans les trois directions), la somme des nombres vaut $1$.

Dans un petit cube $K$ est écrit le nombre $10$. Trois tranches de $1 \times 20 \times 20$, parallèles aux faces du cube, passent par $K$. Calculer la somme de tous les nombres écrits **en dehors** de ces trois tranches.

## Hints

1. Combien de petits cubes sont dans aucune des trois tranches ? Découpez-les en bâtonnets verticaux.
2. Si on additionne les bâtonnets verticaux qui ne sont pas dans les deux tranches verticales, on compte aussi des cubes de la tranche horizontale. Combien ?
3. La somme des nombres de ces cubes de la tranche horizontale se calcule avec des bâtonnets de la tranche horizontale, en retirant un bâtonnet qui contient $K$.

## Solution

Choisissons les axes de façon que $K$ soit dans la tranche **horizontale** $H$ (celle qui est perpendiculaire aux bâtonnets verticaux). Les deux autres tranches passant par $K$ sont verticales.

**Étape 1 : des bâtonnets verticaux.** Il y a $20 \times 20$ bâtonnets verticaux. Ceux qui ne sont dans aucune des deux tranches verticales de $K$ sont au nombre de $19 \times 19 = 361$ (on retire une rangée et une colonne). La somme de leurs nombres vaut $361 \times 1 = 361$.

Chacun de ces bâtonnets a $20$ petits cubes : un seul est dans $H$, et les $19$ autres sont **en dehors** des trois tranches. Si $S$ désigne la somme des $361$ nombres de $H$ qui appartiennent à ces bâtonnets, la somme cherchée est donc
$$361 - S.$$

**Étape 2 : calcul de $S$.** Dans la tranche $H$ (un carré de $20 \times 20$ petits cubes), prenons les $19$ lignes qui ne passent pas par $K$ et qui sont parallèles à une direction fixée de $H$. Chacune est un bâtonnet : sa somme vaut $1$, donc les $19$ lignes ont une somme totale de $19$. Elles contiennent :

- les $361$ cubes de $H$ qui ne sont ni sur la ligne de $K$ ni sur sa colonne : leur somme est $S$ ;
- les $19$ autres cubes de la colonne de $K$ (la colonne de $H$ qui passe par $K$, privée de $K$ lui-même).

La colonne de $K$ est aussi un bâtonnet, de somme $1$. Comme $K$ contient $10$, les $19$ autres cubes ont pour somme $1 - 10 = -9$.

On a donc $19 = S + (-9)$, c'est-à-dire $S = 28$.

**Étape 3.** La somme cherchée est $361 - 28 = 333$.

**Réponse : $333$.**
