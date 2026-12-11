---
id: "41926"
title: "La ville aux trois couleurs de rues"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, degre, parite, double-comptage, coloriage]
adapted_from: null
see_also: ["41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 110048 ; Всероссийская олимпиада по математике, 2000, 4-й этап, 8 класс, задача 2 (автор Дужин С.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=110048"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/110048.html"
---

## Statement

Dans une ville, chaque rue relie deux carrefours. À chaque carrefour aboutissent exactement trois rues. Les rues sont peintes de trois couleurs, de sorte qu'à chaque carrefour, les trois rues qui y aboutissent sont de trois couleurs **différentes**.

Trois routes sortent de la ville : chacune part d'un des carrefours de la ville et se prolonge à l'extérieur. On les considère aussi comme des rues, peintes selon la même règle, mais une seule de leurs extrémités est un carrefour de la ville.

Montrer que ces trois routes sont de trois couleurs différentes.

## Hints

1. Choisis une couleur, par exemple le rouge. Combien de carrefours y a-t-il ? Combien de rues rouges aboutissent à chaque carrefour ?
2. Compte les « bouts de rues rouges » qui arrivent dans les carrefours. Une rue entièrement dans la ville a deux bouts, une route qui sort n'en a qu'un.
3. Que peut-on dire de la parité du nombre de routes rouges qui sortent ? Et pour les deux autres couleurs ?
4. Au total, trois routes sortent. Que dire de la somme de trois nombres de même parité ?

## Solution

Notons $n$ le nombre de carrefours de la ville. Pour chacune des trois couleurs, notons $c_1$, $c_2$, $c_3$ le nombre de routes de cette couleur qui sortent de la ville. On sait que $c_1 + c_2 + c_3 = 3$.

Fixons une couleur $i$. À chaque carrefour aboutit exactement une rue de cette couleur : il y a donc exactement $n$ « bouts » de rues de couleur $i$ qui arrivent dans les carrefours. Comptons-les autrement : une rue de couleur $i$ qui reste dans la ville a deux bouts dans des carrefours, et une route de couleur $i$ qui sort de la ville n'en a qu'un. Si $s_i$ est le nombre de rues de couleur $i$ qui restent dans la ville, on obtient
$$n = 2 s_i + c_i.$$
Ainsi $c_i$ a la même parité que $n$, et ce, **pour chacune des trois couleurs**. Les trois nombres $c_1, c_2, c_3$ ont donc la même parité.

S'ils étaient tous pairs, leur somme serait paire, or elle vaut $3$. Ils sont donc tous impairs : chacun vaut au moins $1$. Comme leur somme est $3$, on a $c_1 = c_2 = c_3 = 1$.

**Conclusion.** Il sort exactement une route de chaque couleur : les trois routes ont des couleurs différentes.

## Going further

Que se passe-t-il si, à chaque carrefour, aboutissent exactement quatre rues de quatre couleurs différentes, et que quatre routes sortent de la ville ? Que dire des couleurs de ces routes ?
