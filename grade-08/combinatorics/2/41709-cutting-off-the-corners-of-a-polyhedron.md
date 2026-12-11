---
id: "41709"
title: "On coupe les coins d'un polyèdre"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [double-comptage, polyedre, aretes]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65841 ; Турнир городов, XXVII турнир (2005/2006), весенний тур, тренировочный вариант, 10-11 класс, задача 1 (автор Г. А. Гальперин)"
  url: "https://problems.ru/view_problem_details_new.php?id=65841"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65841.html"
---

## Statement

Un polyèdre convexe a $100$ arêtes. On coupe chacun de ses sommets par un plan, tout près du sommet, de sorte que deux plans de coupe ne se rencontrent jamais à l'intérieur ni sur la surface du polyèdre. Chaque coin est ainsi remplacé par une petite face plane.

Combien le nouveau polyèdre a-t-il :

a) de sommets ?

b) d'arêtes ?

## Hints

1. Faites un dessin avec un cube : que devient chaque coin quand on le coupe ?
2. Où se trouvent les sommets du nouveau polyèdre ? Sur quoi sont-ils posés ?
3. Pour les arêtes, comptez combien d'arêtes partent de chaque nouveau sommet, puis pensez qu'une arête a deux extrémités.

## Solution

**a) Les sommets.** Un plan de coupe placé tout près d'un sommet $S$ ne coupe que les arêtes qui partent de $S$, chacune en un point. Les sommets du nouveau polyèdre sont exactement ces points de coupe.

Chaque arête de l'ancien polyèdre est coupée deux fois, une fois près de chacune de ses extrémités, et les deux points de coupe sont différents. Le nouveau polyèdre a donc

$$2 \times 100 = 200 \text{ sommets.}$$

**b) Les arêtes.** Regardons un nouveau sommet $P$, posé sur une ancienne arête $[ST]$ près de $S$. Il en part exactement trois arêtes :

- le morceau qui reste de l'ancienne arête $[ST]$ ;
- deux côtés de la petite face qui remplace le coin $S$.

Chacun des $200$ sommets est donc l'extrémité de $3$ arêtes, ce qui fait $200 \times 3 = 600$ extrémités. Comme chaque arête a deux extrémités, on l'a comptée deux fois :

$$\frac{600}{2} = 300 \text{ arêtes.}$$

**Réponse : a) $200$ sommets ; b) $300$ arêtes.**

## Going further

On peut vérifier avec un cube ($12$ arêtes) : en coupant ses huit coins on obtient $24$ sommets et $36$ arêtes, c'est bien $2 \times 12$ et $3 \times 12$.
