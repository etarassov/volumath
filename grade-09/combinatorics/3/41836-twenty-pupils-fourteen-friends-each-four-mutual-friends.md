---
id: "41836"
title: "Vingt élèves, au moins quatorze amis chacun : quatre amis à la fois ?"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe, degre, minoration, construction, denombrement, algorithme]
adapted_from: null
see_also: ["41501"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35734 ; сайт (без указания источника)"
  url: "https://problems.ru/view_problem_details_new.php?id=35734"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35734.html"
---

## Statement

Dans une classe de $20$ élèves, chacun est ami avec au moins $14$ autres (l'amitié est réciproque).

Peut-on affirmer qu'il existe **quatre** élèves qui sont tous amis deux à deux ?

## Hints

1. Prends un élève $A$. Combien d'élèves ne sont pas ses amis ?
2. Garde seulement les amis de $A$. Prends l'un d'eux, $B$, et garde seulement ceux qui sont aussi amis de $B$.
3. Recommence une troisième fois avec $C$ : combien reste-t-il d'élèves ?

## Solution

Imaginons que tous les élèves sont dans une salle. Un élève a au plus $19 - 14 = 5$ non-amis.

1. Choisissons un élève $A$. Faisons sortir de la salle tous les non-amis de $A$ (au plus $5$). Il reste au moins $20 - 5 = 15$ élèves dans la salle, **$A$ compris**, et tous les autres sont des amis de $A$.
2. Choisissons un élève $B$ dans la salle, $B \neq A$. Faisons sortir tous les non-amis de $B$ (au plus $5$). Il reste au moins $15 - 5 = 10$ élèves, dont $A$ et $B$, qui sont amis ; tous les autres sont amis de $A$ et de $B$.
3. Choisissons un élève $C$ dans la salle, $C \neq A, B$. Faisons sortir tous les non-amis de $C$ (au plus $5$). Il reste au moins $10 - 5 = 5$ élèves, dont $A$, $B$ et $C$, qui sont amis deux à deux ; tous les autres sont amis de $A$, de $B$ et de $C$.

Il reste au moins $5$ élèves dans la salle, donc au moins $2$ autres que $A$, $B$, $C$. Prenons-en un, $D$. Les élèves $A$, $B$, $C$, $D$ sont amis deux à deux.

**Conclusion :** oui, on peut l'affirmer.
