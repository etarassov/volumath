---
id: "41907"
title: "Sept garçons qui ont au moins trois frères"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, degre, principe-des-tiroirs, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["41908"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79570 ; Московская математическая олимпиада, 53-я (1990), 9 класс, задача 1"
  url: "https://problems.ru/view_problem_details_new.php?id=79570"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/79570.html"
---

## Statement

Dans une bande de sept garçons, chacun a, parmi les six autres, au moins trois frères. Montrer que les sept garçons sont tous frères les uns des autres.

(On admet que si deux garçons sont frères d'un même troisième, alors ils sont frères entre eux.)

## Hints

1. Prends deux garçons quelconques et suppose qu'ils ne sont **pas** frères. Combien d'autres garçons reste-t-il ?
2. Chacun des deux a au moins trois frères parmi ces autres garçons. Que peut-on dire de leurs frères ?
3. Un garçon qui est frère des deux est un lien entre eux.

## Solution

Prenons deux garçons quelconques, $A$ et $B$, et supposons qu'ils ne soient **pas** frères.

Il reste cinq autres garçons dans la bande. Comme $A$ a au moins trois frères parmi les six autres et que $B$ n'en fait pas partie, $A$ a au moins trois frères parmi ces cinq garçons. De même, $B$ a au moins trois frères parmi ces cinq garçons.

Or $3 + 3 = 6$ est plus grand que $5$. Les deux groupes de frères ne peuvent donc pas être complètement séparés : l'un des cinq garçons, disons $C$, est à la fois frère de $A$ et frère de $B$.

Mais alors $A$ et $B$ sont frères d'un même garçon $C$, donc frères entre eux, ce qui contredit notre hypothèse.

**Conclusion.** Deux garçons quelconques de la bande sont frères : les sept garçons sont tous frères.

## Going further

Quel est le plus petit nombre de frères que chaque garçon doit avoir parmi les autres pour que le résultat reste vrai avec huit garçons au lieu de sept ?
