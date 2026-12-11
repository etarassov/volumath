---
id: "41569"
title: "Trois lancers de dé et au moins un six"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, principe-multiplicatif, complementaire, des]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30355 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, глава 3 «Комбинаторика-1», задача 046"
  url: "https://problems.ru/view_problem_details_new.php?id=30355"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30355.html"
---

## Statement

On lance un dé trois fois de suite et on note les trois résultats dans l'ordre, par exemple $(2, 6, 6)$ ou $(6, 1, 3)$.

Combien de ces suites de trois résultats contiennent au moins un $6$ ?

## Hints

1. Combien y a-t-il de suites de trois résultats en tout ?
2. « Au moins un $6$ » se découpe en beaucoup de cas. Le contraire, « aucun $6$ », est beaucoup plus simple à compter.

## Solution

**Toutes les suites.** Chaque lancer a $6$ résultats possibles, et chaque résultat d'un lancer peut se combiner avec chaque résultat des autres. Il y a donc $6 \times 6 \times 6 = 216$ suites.

**Les suites sans $6$.** Si aucun lancer ne donne $6$, chaque lancer n'a plus que $5$ résultats possibles. Il y a donc $5 \times 5 \times 5 = 125$ suites sans aucun $6$.

**Les suites avec au moins un $6$.** Ce sont toutes les autres :

$$216 - 125 = 91.$$

**Réponse.** $91$ suites contiennent au moins un $6$.

## Going further

On peut aussi compter directement : exactement un $6$ donne $3 \times 25 = 75$ suites (on choisit la place du $6$, puis les deux autres résultats parmi $5$), exactement deux $6$ donnent $3 \times 5 = 15$ suites, et trois $6$ en donnent $1$. On retrouve $75 + 15 + 1 = 91$, mais avec plus de travail. Passer par le contraire est souvent le bon réflexe dès qu'on lit « au moins un ».
