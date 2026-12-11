---
id: "41760"
title: "Le va-et-vient d'un point sur une droite"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [denombrement, maximum, minimum, chemins]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65345 ; Заочная олимпиада по теории вероятностей и статистике, 2013, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=65345"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65345.html"
---

## Statement

Un point part de l'origine d'une droite graduée. Il fait $a$ pas d'une unité vers la droite et $b$ pas d'une unité vers la gauche, dans un ordre quelconque, avec $a > b$.

L'**étendue** du parcours est la différence entre la plus grande et la plus petite abscisse que le point a occupées au cours du trajet (l'origine compte).

a) Quelle est la plus grande étendue possible ?

b) Quelle est la plus petite étendue possible ?

c) Combien y a-t-il de suites de pas pour lesquelles l'étendue est la plus grande possible ?

## Hints

1. Pour b), regardez où se trouve le point à la fin, quel que soit l'ordre des pas.
2. Pour a), entre le moment où le point est le plus bas et celui où il est le plus haut, combien de pas vers la droite a-t-il pu faire au maximum ?
3. Pour c), si l'étendue vaut exactement $a$, que peut-on dire des $a$ pas vers la droite ?

## Solution

**b) Étendue minimale.** Quel que soit l'ordre des pas, le point finit en $a - b$. Il a donc occupé au moins les positions $0$ et $a - b$, et l'étendue est au moins $a - b$. Cette valeur est atteinte : on fait $b$ fois « un pas à droite puis un pas à gauche », puis $a - b$ pas vers la droite. Le point reste entre $0$ et $a - b$.

**a) Étendue maximale.** Soit $m$ la plus petite abscisse atteinte et $M$ la plus grande.

- Si le point atteint $m$ avant $M$, il monte de $m$ à $M$ en un certain temps. Pendant ce temps, il monte d'au plus le nombre de ses pas vers la droite, donc $M - m \leqslant a$.
- Si le point atteint $M$ avant $m$, il descend de $M$ à $m$, et il descend d'au plus le nombre de ses pas vers la gauche, donc $M - m \leqslant b < a$.

Dans les deux cas l'étendue est au plus $a$. Elle vaut $a$ si le point fait d'abord ses $a$ pas vers la droite : il va de $0$ à $a$. Le maximum est donc $a$.

**c) Nombre de suites d'étendue maximale.** Supposons l'étendue égale à $a$. D'après ce qui précède, le point atteint son minimum avant son maximum. Entre ces deux moments, il monte de $a$ unités avec au plus $a$ pas vers la droite : il fait donc **tous** ses pas vers la droite, et uniquement eux, pendant cette montée. Les $a$ pas vers la droite sont consécutifs.

Réciproquement, si les $a$ pas vers la droite sont consécutifs, précédés de $k$ pas vers la gauche ($0 \leqslant k \leqslant b$) et suivis de $b - k$ pas vers la gauche, le point descend jusqu'à $-k$, monte jusqu'à $a - k$, puis redescend jusqu'à $a - b > 0$ : son minimum est $-k$, son maximum $a - k$ et l'étendue vaut $a$.

Il reste à choisir le nombre $k$ de pas vers la gauche placés avant le bloc des pas vers la droite : $k = 0, 1, \ldots, b$. Il y a donc $b + 1$ suites.

**Réponses : a) $a$ ; b) $a - b$ ; c) $b + 1$.**
