---
id: "41708"
title: "2004 en somme de nombres presque égaux"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [denombrement, bijection, division-euclidienne]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65550 ; Турнир городов, XXVI турнир (2004/2005), осенний тур, тренировочный вариант, 10-11 класс, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=65550"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65550.html"
---

## Statement

On dit que deux entiers sont **presque égaux** si leur différence vaut $0$ ou $1$.

De combien de façons peut-on écrire $2004$ comme une somme d'entiers strictement positifs, deux à deux presque égaux ? La somme peut n'avoir qu'un seul terme. Deux écritures qui ne diffèrent que par l'ordre des termes comptent pour une seule.

Par exemple, $2004 = 1002 + 1002$ et $2004 = 669 + 668 + 667$ : la première convient, la seconde non, car $669 - 667 = 2$.

## Hints

1. Essayez d'abord avec un petit nombre, par exemple $7$ : écrivez toutes les écritures possibles.
2. Si l'écriture a $n$ termes, ces termes ne peuvent prendre que deux valeurs voisines, $q$ et $q + 1$.
3. Une fois le nombre de termes $n$ choisi, l'écriture est-elle déterminée ? Pensez à la division euclidienne de $2004$ par $n$.

## Solution

**Une écriture est déterminée par son nombre de termes.** Prenons une écriture qui convient, avec $n$ termes. Tous ses termes sont presque égaux deux à deux, donc ils prennent au plus deux valeurs voisines : disons que $r$ termes valent $q + 1$ et que les $n - r$ autres valent $q$, avec $0 \leqslant r < n$ (si tous les termes sont égaux, $r = 0$). Alors

$$2004 = (n - r)\,q + r\,(q + 1) = n q + r, \qquad 0 \leqslant r < n .$$

C'est exactement la division euclidienne de $2004$ par $n$ : $q$ est le quotient et $r$ le reste. Ils sont donc imposés par $n$, et l'écriture aussi.

**Chaque nombre de termes donne une écriture.** Inversement, pour chaque $n$ de $1$ à $2004$, divisons $2004$ par $n$ : $2004 = nq + r$ avec $0 \leqslant r < n$. Comme $n \leqslant 2004$, le quotient $q$ vaut au moins $1$. En prenant $r$ termes égaux à $q + 1$ et $n - r$ termes égaux à $q$, on obtient bien une écriture de $2004$ en $n$ termes strictement positifs presque égaux.

Par exemple, $n = 5$ donne $2004 = 5 \times 400 + 4$, soit $401 + 401 + 401 + 401 + 400$.

Les écritures correspondent donc exactement aux nombres de termes possibles, de $1$ à $2004$.

**Réponse : il y a $2004$ façons.**
