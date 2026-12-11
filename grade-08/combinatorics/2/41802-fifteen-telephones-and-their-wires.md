---
id: "41802"
title: "Quinze téléphones et leurs fils"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 12
tags: [parite, graphe, degre, lemme-des-poignees-de-main]
adapted_from: null
see_also: ["41803", "41813"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30421 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 6, «Графы-1», задача 8"
  url: "https://problems.ru/view_problem_details_new.php?id=30421"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30421.html"
---

## Statement

Dans la ville de Petitbourg, il y a $15$ téléphones. On veut les relier deux à deux par des fils (un fil relie exactement deux téléphones), de façon que :

- $4$ téléphones soient chacun reliés à exactement $3$ autres,
- $8$ téléphones soient chacun reliés à exactement $6$ autres,
- $3$ téléphones soient chacun reliés à exactement $5$ autres.

Est-ce possible ?

## Hints

1. Combien de « bouts de fil » y a-t-il en tout aux téléphones ?
2. Un fil a deux bouts, un à chaque téléphone.
3. Additionne, pour chaque téléphone, le nombre de fils qui y sont branchés.

## Solution

Comptons les « bouts de fil » branchés sur les téléphones. Un fil a deux bouts, donc le nombre total de bouts est **le double du nombre de fils** : c'est un nombre pair.

Mais, d'après l'énoncé, ce nombre vaudrait
$$4 \times 3 + 8 \times 6 + 3 \times 5 = 12 + 48 + 15 = 75,$$
qui est impair. Contradiction.

**Conclusion :** non, ce n'est pas possible.
