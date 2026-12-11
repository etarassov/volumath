---
id: "41829"
title: "Cinquante savants et la table ronde"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, degre, principe-des-tiroirs, construction, denombrement, minoration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30810 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 13, «Графы-2», задача 32"
  url: "https://problems.ru/view_problem_details_new.php?id=30810"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30810.html"
---

## Statement

À un colloque, $50$ savants sont présents, et chacun connaît **au moins $25$** des autres participants (connaître est réciproque).

Démontrer qu'on peut choisir quatre de ces savants et les asseoir autour d'une table ronde de sorte que chacun soit assis entre deux personnes qu'il connaît.

## Hints

1. Si tout le monde se connaît, c'est facile. Sinon, prends deux savants qui ne se connaissent pas.
2. Combien de personnes connaissent chacun d'eux, parmi les $48$ autres ? Ont-ils forcément des connaissances communes ?
3. Autour de la table, place les deux inconnus l'un en face de l'autre.

## Solution

Si deux savants quelconques se connaissent, on prend n'importe quels quatre savants, et tout va bien.

Sinon, choisissons deux savants $X$ et $Y$ qui **ne se connaissent pas**. Parmi les $48$ autres savants (tous sauf $X$ et $Y$), $X$ en connaît au moins $25$ et $Y$ en connaît au moins $25$. Si $X$ et $Y$ n'avaient aucune connaissance commune, cela ferait au moins $25 + 25 = 50$ personnes différentes parmi $48$ : c'est impossible. Ils ont donc au moins $50 - 48 = 2$ connaissances communes ; appelons-les $U$ et $V$.

Asseyons autour de la table, dans cet ordre, $X$, $U$, $Y$, $V$. Les voisins de table sont $X$ et $U$, $U$ et $Y$, $Y$ et $V$, $V$ et $X$, qui se connaissent tous. Chacun est donc assis entre deux personnes qu'il connaît.

**Conclusion :** ce placement existe toujours.
