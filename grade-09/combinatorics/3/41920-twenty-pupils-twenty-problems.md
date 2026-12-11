---
id: "41920"
title: "Vingt élèves, vingt problèmes, un problème exposé chacun"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, degre, appariement, construction, reformulation, cycle]
adapted_from: null
see_also: ["41919"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 77930 ; Московская математическая олимпиада, 14-я (1951), 7-8 класс, 2-й тур, задача 3 (книга Иванов С.В. «Математический кружок», гл. 5 «Графы», задача 5)"
  url: "https://problems.ru/view_problem_details_new.php?id=77930"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/77930.html"
---

## Statement

À une séance de soutien, $20$ élèves ont étudié $20$ problèmes. Chaque élève a résolu exactement deux problèmes, et chaque problème a été résolu par exactement deux élèves.

Montrer qu'on peut organiser la correction de façon que chaque élève présente **un** des problèmes qu'il a résolus, et que tous les problèmes soient présentés.

## Hints

1. Dessine un point par élève, et un trait entre deux élèves qui ont résolu le même problème. Combien de traits part de chaque point ?
2. Que forment des points d'où partent chacun exactement deux traits ?
3. Oriente chaque boucle : fais-la tourner dans un seul sens. Chaque élève présente le problème qui est sur le trait qui sort de son point.

## Solution

Dessinons un point pour chacun des $20$ élèves. Pour chacun des $20$ problèmes, relions par un trait (étiqueté par le problème) les deux élèves qui l'ont résolu.

Chaque élève a résolu deux problèmes : de chaque point partent donc **exactement deux traits**. Si l'on part d'un point et qu'on avance de trait en trait, on ne peut jamais être bloqué (de chaque point on repart par l'autre trait) et on ne bifurque jamais. On finit donc par revenir au point de départ : le dessin se décompose en **boucles** (une boucle peut n'avoir que deux points, avec deux traits : deux élèves ayant résolu les deux mêmes problèmes).

Choisissons un sens de parcours pour chaque boucle. Chaque élève présente alors le problème écrit sur le trait qui **sort** de son point dans ce sens. Vérifions :

- chaque élève présente exactement un problème, qu'il a bien résolu (un des deux traits de son point) ;
- chaque trait sort d'exactement un point : chaque problème est donc présenté exactement une fois, ce qui signifie que tous les $20$ problèmes sont présentés.

**Conclusion.** Cette organisation convient.

## Going further

Que devient le résultat si chaque élève a résolu $3$ problèmes et chaque problème a été résolu par $3$ élèves ? (On peut montrer qu'il est encore vrai, mais c'est plus difficile.)
