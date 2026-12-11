---
id: "41722"
title: "Les bornes kilométriques à deux chiffres"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [chiffres, denombrement, disjonction-de-cas]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78097 ; Московская математическая олимпиада, XX (1957), 7 класс, 1-й тур, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=78097"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78097.html"
---

## Statement

La route qui va de la ville A à la ville B mesure $999$ km. À chaque kilomètre se dresse une borne qui indique, sur trois chiffres, la distance jusqu'à A et la distance jusqu'à B :

$$000 \,|\, 999, \quad 001 \,|\, 998, \quad 002 \,|\, 997, \quad \ldots, \quad 999 \,|\, 000 .$$

Combien de ces bornes ne portent que **deux chiffres différents** au total ?

Par exemple, la borne $090 \,|\, 909$ convient : on n'y voit que des $0$ et des $9$.

## Hints

1. Si la distance jusqu'à A s'écrit $abc$, que vaut la distance jusqu'à B ? Regardez chaque chiffre séparément.
2. Si les trois chiffres $a, b, c$ sont égaux, combien de chiffres différents voit-on sur la borne ?
3. Si $a, b, c$ ne prennent que deux valeurs $x$ et $y$, les chiffres de l'autre côté valent $9 - x$ et $9 - y$. Quand est-ce que cela ne fait que deux chiffres en tout ?

## Solution

Si la distance jusqu'à A s'écrit $abc$, la distance jusqu'à B vaut $999 - abc$, qui s'écrit $(9 - a)(9 - b)(9 - c)$ : chaque chiffre est remplacé par son complément à $9$, sans aucune retenue.

Les chiffres $a, b, c$ prennent une, deux ou trois valeurs différentes. S'ils en prennent trois, il y a déjà trois chiffres différents d'un côté de la borne, elle ne convient pas.

**Cas 1 : $a = b = c$.** On voit le chiffre $a$ et le chiffre $9 - a$, qui sont différents car $9$ est impair. C'est exactement deux chiffres : les $10$ bornes $000 \,|\, 999$, $111 \,|\, 888$, …, $999 \,|\, 000$ conviennent.

**Cas 2 : $a, b, c$ prennent exactement deux valeurs $x \neq y$.** De l'autre côté on voit $9 - x$ et $9 - y$. Pour qu'il n'y ait que deux chiffres en tout, il faut que $\{9 - x, 9 - y\} = \{x, y\}$. Comme $9 - x \neq x$, il faut $9 - x = y$, c'est-à-dire $x + y = 9$.

Il y a $5$ paires de chiffres de somme $9$ : $\{0, 9\}$, $\{1, 8\}$, $\{2, 7\}$, $\{3, 6\}$, $\{4, 5\}$.

Pour une paire $\{x, y\}$, les nombres de trois chiffres écrits avec $x$ et $y$, en utilisant vraiment les deux, sont au nombre de $2^3 - 2 = 6$ : chacun des trois chiffres vaut $x$ ou $y$, et on retire $xxx$ et $yyy$. Cela fait $5 \times 6 = 30$ bornes.

Au total, $10 + 30 = 40$ bornes conviennent.

**Réponse : $40$ bornes.**
