---
id: "42105"
title: "Un polyèdre colorié en deux couleurs"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [double-comptage, polyedre, coloriage, multiples, divisibilite]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31087 ; Иванов С.В., « Математический кружок », глава 5 « Графы », задача 19"
  url: "https://problems.ru/view_problem_details_new.php?id=31087"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31087.html"
---

## Statement

Les faces d'un polyèdre sont coloriées en blanc et en noir de sorte que deux faces voisines (qui ont une arête en commun) n'ont jamais la même couleur.

On sait que toutes les faces, sauf une, ont un nombre d'arêtes multiple de $3$.

Montrer que la dernière face a, elle aussi, un nombre d'arêtes multiple de $3$.

## Hints

1. Pensez à un cube, colorié de cette façon : combien d'arêtes ont les faces blanches en tout ? Les faces noires ?
2. Chaque arête du polyèdre touche exactement deux faces. De quelles couleurs ?
3. Comptez de deux façons le nombre total d'arêtes : à l'aide des faces blanches, puis des faces noires.

## Solution

Chaque arête du polyèdre est commune à exactement deux faces, et ces deux faces sont voisines, donc de couleurs différentes : **chaque arête touche une face blanche et une face noire**.

Soit $E$ le nombre d'arêtes du polyèdre. En additionnant les nombres d'arêtes de toutes les faces **blanches**, on compte chaque arête exactement une fois. Il en va de même pour les faces **noires**. Donc :

$$\text{(somme des nombres d'arêtes des faces blanches)} = E = \text{(somme des nombres d'arêtes des faces noires)}.$$

Supposons que la face « exceptionnelle » soit blanche (sinon, on échange les couleurs).

- Toutes les faces noires ont un nombre d'arêtes multiple de $3$, donc la somme pour les faces noires est un multiple de $3$ : $E$ est un multiple de $3$.
- Alors la somme pour les faces blanches est aussi un multiple de $3$. Tous ses termes sauf un sont des multiples de $3$ : le dernier terme, c'est-à-dire le nombre d'arêtes de la face exceptionnelle, est donc lui aussi un multiple de $3$ (la différence de deux multiples de $3$ est un multiple de $3$).

**La dernière face a donc un nombre d'arêtes multiple de $3$.**

## Going further

Le même raisonnement marche avec n'importe quel nombre à la place de $3$. Que se passe-t-il pour un cube ? Est-il possible de colorier les faces d'un tétraèdre de cette façon ?
