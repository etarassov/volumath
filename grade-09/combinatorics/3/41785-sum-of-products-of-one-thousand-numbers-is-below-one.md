---
id: "41785"
title: "Sommes de produits de mille nombres, parmi 1959 nombres de somme 1"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [developpement, produit, somme, majoration, sous-ensembles]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78178 ; Московская математическая олимпиада, 1959 (22-я), 9 класс, 1-й тур, задача 1"
  url: "https://problems.ru/view_problem_details_new.php?id=78178"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78178.html"
---

## Statement

On a $1959$ nombres strictement positifs $a_1, a_2, \ldots, a_{1959}$ dont la somme vaut $1$. On forme toutes les « combinaisons » de $1000$ de ces nombres (deux combinaisons qui ne diffèrent que par l'ordre des nombres sont considérées comme la même). Pour chaque combinaison, on calcule le produit des $1000$ nombres, puis on additionne tous ces produits.

Montrer que cette somme est strictement inférieure à $1$.

## Hints

1. Quelle puissance de $a_1 + a_2 + \cdots + a_{1959}$ vaut $1$ ?
2. Quand on développe ce produit de $1000$ parenthèses identiques, que représente chaque terme obtenu ?
3. Les produits qui nous intéressent apparaissent-ils tous dans ce développement ? Y a-t-il d'autres termes ?

## Solution

Comme $a_1 + a_2 + \cdots + a_{1959} = 1$, on a
$$1 = (a_1 + a_2 + \cdots + a_{1959})^{1000}.$$

Développons ce produit de $1000$ parenthèses égales. Pour développer, on choisit un terme $a_i$ dans chaque parenthèse et on multiplie : on obtient une somme de tous les produits de $1000$ facteurs $a_{i_1} a_{i_2} \cdots a_{i_{1000}}$, chaque suite de choix $(i_1, \ldots, i_{1000})$ donnant un terme.

Chaque produit de la somme de l'énoncé (une combinaison de $1000$ nombres **différents**, pris dans n'importe quel ordre) apparaît dans ce développement, au moins une fois (en fait $1000!$ fois, une fois par ordre possible, mais une seule suffit). Mais le développement contient aussi d'autres termes, par exemple $a_1^{1000}$ où le même nombre est choisi $1000$ fois : ce terme n'est pas un produit de $1000$ nombres différents.

Tous les termes sont strictement positifs. La somme de l'énoncé est donc **strictement** plus petite que la somme de tous les termes du développement, c'est-à-dire que $1$.

**Conclusion : la somme des produits est strictement inférieure à $1$.**
