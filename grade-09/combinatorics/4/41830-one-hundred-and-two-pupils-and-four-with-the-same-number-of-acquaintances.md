---
id: "41830"
title: "Cent deux élèves et quatre élèves au même nombre de connaissances"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, degre, parite, principe-des-tiroirs, raisonnement-par-l-absurde, lemme-des-poignees-de-main]
adapted_from: null
see_also: ["41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30811 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 13, «Графы-2», задача 33"
  url: "https://problems.ru/view_problem_details_new.php?id=30811"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30811.html"
---

## Statement

Dans une école, chacun des $102$ élèves connaît au moins $68$ autres élèves (connaître est réciproque).

Démontrer qu'il y a **quatre élèves** qui connaissent exactement le même nombre d'autres élèves.

## Hints

1. Entre quelles valeurs peut varier le nombre de connaissances d'un élève ? Combien de valeurs possibles y a-t-il ?
2. Raisonne par l'absurde : si jamais quatre élèves n'ont le même nombre, combien d'élèves peut-il y avoir pour chaque valeur ?
3. Regarde les élèves qui ont un nombre **impair** de connaissances : y en a-t-il un nombre pair ?

## Solution

Le nombre de connaissances d'un élève est compris entre $68$ et $101$ (il y a $101$ autres élèves) : il y a $101 - 68 + 1 = 34$ valeurs possibles.

Supposons, par l'absurde, que pour **aucune** valeur il n'y ait $4$ élèves qui l'aient. Alors, pour chaque valeur, il y a au plus $3$ élèves. Avec $34$ valeurs, cela fait au plus $34 \times 3 = 102$ élèves. Comme il y a exactement $102$ élèves, **chaque** valeur de $68$ à $101$ est prise par exactement $3$ élèves.

Comptons alors les élèves ayant un nombre **impair** de connaissances. Les valeurs impaires entre $68$ et $101$ sont $69, 71, \ldots, 101$ : il y en a $17$. À $3$ élèves chacune, cela fait $17 \times 3 = 51$ élèves, un nombre **impair**.

Or le nombre d'élèves qui ont un nombre impair de connaissances est toujours **pair** (la somme de tous les nombres de connaissances est le double du nombre de paires de connaissances, donc elle est paire ; elle ne peut contenir un nombre impair de termes impairs). Contradiction.

**Conclusion :** il y a quatre élèves au même nombre de connaissances.
