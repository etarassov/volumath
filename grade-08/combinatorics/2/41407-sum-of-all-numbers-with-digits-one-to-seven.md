---
id: "41407"
title: "La somme de tous les nombres écrits avec 1, 2, 3, 4, 5, 6, 7"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [permutations, divisibilite, chiffres, somme]
adapted_from: null
see_also: ["41632"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78487 ; Московская математическая олимпиада, 26-я (1963), 11 класс, 1 тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=78487"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78487.html"
---

## Statement

On écrit tous les nombres de sept chiffres dans lesquels chacun des chiffres $1, 2, 3, 4, 5, 6, 7$ apparaît exactement une fois.

Montrer que la somme de tous ces nombres est divisible par $9$.

## Hints

1. Combien y a-t-il de tels nombres ?
2. Que vaut la somme des chiffres de chacun de ces nombres ? Que dit le critère de divisibilité par $9$ ?
3. Un nombre et la somme de ses chiffres ont le même reste dans la division par $9$.

## Solution

**Combien de nombres.** Le premier chiffre peut être choisi de $7$ façons, le deuxième de $6$, et ainsi de suite. Il y a donc $7 \times 6 \times 5 \times 4 \times 3 \times 2 \times 1 = 5040$ nombres.

**Le reste de chacun.** Chacun de ces nombres a pour somme de chiffres $1 + 2 + \cdots + 7 = 28$. Or un nombre a le même reste dans la division par $9$ que la somme de ses chiffres (c'est ce qui justifie le critère de divisibilité par $9$). Comme $28 = 3 \times 9 + 1$, chacun des $5040$ nombres s'écrit $9q + 1$.

**La somme.** En additionnant $5040$ nombres de la forme $9q + 1$, on obtient un multiple de $9$ plus $5040$. Or $5040 = 9 \times 560$ est lui-même un multiple de $9$. La somme est donc divisible par $9$.

**La somme de tous ces nombres est bien un multiple de $9$.**

## Going further

On peut aussi calculer la somme exactement. Chaque chiffre occupe chaque position dans $720$ nombres (on place ce chiffre, puis on range les $6$ autres de $720$ façons). La somme vaut donc
$$720 \times 28 \times 1\,111\,111 = 22\,399\,997\,760,$$
et $720 = 9 \times 80$ montre de nouveau la divisibilité par $9$.
