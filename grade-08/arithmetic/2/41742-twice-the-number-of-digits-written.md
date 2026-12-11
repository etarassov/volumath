---
id: "41742"
title: "Le double du nombre de chiffres écrits"
grade: 8
theme: arithmetic
difficulty: 2
duration_min: 15
tags: [chiffres, mise-en-equation, nombre-de-chiffres]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 108978 ; XII Белорусская республиканская математическая олимпиада (1962), задача 7.4"
  url: "https://problems.ru/view_problem_details_new.php?id=108978"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/108978.html"
---

## Statement

Trouver un nombre de trois chiffres dont le double est égal au nombre total de chiffres qu'il faut écrire pour noter, à la suite, tous les entiers de $1$ jusqu'à ce nombre.

## Hints

1. Combien de chiffres faut-il pour écrire les nombres de $1$ à $9$ ? De $10$ à $99$ ?
2. Si le nombre cherché est $x$, combien y a-t-il de nombres de trois chiffres entre $100$ et $x$ ?
3. Écrivez une équation en $x$.

## Solution

Appelons $x$ le nombre cherché, avec $100 \leqslant x \leqslant 999$. Comptons les chiffres écrits de $1$ à $x$ :

- les $9$ nombres de $1$ à $9$ ont chacun un chiffre : $9$ chiffres ;
- les $90$ nombres de $10$ à $99$ ont chacun deux chiffres : $180$ chiffres ;
- les nombres de $100$ à $x$ sont au nombre de $x - 99$ et ont chacun trois chiffres : $3(x - 99)$ chiffres.

En tout, $9 + 180 + 3(x - 99) = 3x - 108$ chiffres. On veut que ce soit égal à $2x$ :

$$2x = 3x - 108, \qquad \text{donc} \qquad x = 108 .$$

Vérification : de $1$ à $108$ on écrit $9 + 180 + 3 \times 9 = 216 = 2 \times 108$ chiffres.

**Réponse : $108$.**
