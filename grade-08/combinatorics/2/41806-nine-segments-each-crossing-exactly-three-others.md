---
id: "41806"
title: "Neuf segments qui en coupent chacun exactement trois autres"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 12
tags: [parite, graphe, degre, lemme-des-poignees-de-main, geometrie-combinatoire]
adapted_from: null
see_also: ["0485", "41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30426 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 6, «Графы-1», задача 13"
  url: "https://problems.ru/view_problem_details_new.php?id=30426"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30426.html"
---

## Statement

Peut-on tracer dans le plan $9$ segments de sorte que chacun d'eux en coupe exactement $3$ autres ?

## Hints

1. Pour chaque segment, note le nombre de segments qu'il coupe, et additionne tout.
2. Quand le segment $s$ coupe le segment $t$, on a aussi : $t$ coupe $s$.

## Solution

Supposons que ce soit possible. Pour chaque segment, notons le nombre de segments qu'il coupe : c'est $3$. Additionnons : on obtient $9 \times 3 = 27$.

Mais chaque croisement entre deux segments est compté deux fois dans cette somme (une fois pour chacun des deux segments). La somme est donc le double du nombre de croisements : elle est paire. Or $27$ est impair.

**Conclusion :** non, c'est impossible.
