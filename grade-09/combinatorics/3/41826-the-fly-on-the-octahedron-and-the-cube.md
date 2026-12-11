---
id: "41826"
title: "La mouche sur l'octaèdre et sur le cube"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, degre, chemin-eulerien, polyedre, parite, construction]
adapted_from: null
see_also: ["41822", "41818"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32022 ; Турнир им. Ломоносова, 1982 (5-й), задача 3 ; énoncé voisin : 35363 (scarabée sur le cube)"
  url: "https://problems.ru/view_problem_details_new.php?id=32022"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/32022.html"
---

## Statement

Une mouche est posée sur un sommet d'un polyèdre. Peut-elle se déplacer le long des arêtes de façon à passer **exactement une fois** par chaque arête, puis à revenir à son sommet de départ, si le polyèdre est :

a) un octaèdre (huit faces triangulaires, six sommets, douze arêtes, quatre arêtes en chaque sommet) ;

b) un cube ?

c) Un scarabée marche le long des arêtes d'un cube. Peut-il passer exactement une fois par chaque arête **sans** être obligé de revenir au départ ?

## Hints

1. a) Nomme les sommets de l'octaèdre $A, B, C$ et leurs opposés $A', B', C'$. Deux sommets sont reliés par une arête sauf s'ils sont opposés.
2. b) Combien d'arêtes partent de chaque sommet du cube ?
3. c) Combien de sommets peuvent être le départ ou l'arrivée du trajet ?

## Solution

**a) Oui.** Notons $A, B, C$ trois sommets deux à deux voisins et $A', B', C'$ leurs sommets opposés. Deux sommets sont reliés par une arête sauf s'ils sont opposés. Le trajet
$$A \to B \to A' \to C' \to B \to C \to A \to C' \to B' \to C \to A' \to B' \to A$$
utilise $12$ arêtes, toutes distinctes (aucune n'est entre deux sommets opposés, et l'on vérifie qu'on obtient bien chacune des $12$ arêtes une seule fois), et revient en $A$.

**b) Non.** Dans un trajet fermé, chaque fois que la mouche arrive en un sommet, elle en repart, par une autre arête. Les arêtes qui aboutissent en un sommet sont donc utilisées deux par deux : leur nombre doit être pair. Mais en chaque sommet du cube aboutissent $3$ arêtes, un nombre impair. C'est impossible.

**c) Non.** Dans un trajet qui n'a pas besoin d'être fermé, seuls le départ et l'arrivée peuvent avoir un nombre impair d'arêtes utilisées (voir b). Les $8$ sommets du cube ont chacun $3$ arêtes ; il y aurait $8 > 2$ sommets « impairs » : impossible.
