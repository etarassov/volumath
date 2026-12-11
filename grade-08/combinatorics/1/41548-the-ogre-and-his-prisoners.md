---
id: "41548"
title: "L'ogre et ses vingt-cinq prisonniers"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, principe-multiplicatif, ordre, combinaisons]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 104046 ; кружок ВМШ при 57 школе, 7 класс, 2005/06, занятие 13 «Свобода выбора», задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=104046"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/104046.html"
---

## Statement

Dans le cachot d'un ogre croupissent $25$ prisonniers.

a) De combien de façons l'ogre peut-il en choisir trois, un pour son petit-déjeuner, un pour son déjeuner et un pour son dîner ? Ici l'ordre compte.

b) Et de combien de façons peut-il en choisir trois à libérer ?

## Hints

1. Pour a), choisis d'abord le petit-déjeuner, puis le déjeuner, puis le dîner. Combien de choix à chaque étape ?
2. Pour b), le groupe des trois libérés ne dépend pas de l'ordre. Combien de fois le même groupe de trois a-t-il été compté en a) ?

## Solution

**a)** Pour le petit-déjeuner, l'ogre a $25$ choix. Il en reste $24$ pour le déjeuner, puis $23$ pour le dîner. Chaque choix à une étape peut se combiner avec chaque choix aux autres étapes, donc il y a

$$25 \times 24 \times 23 = 13\,800 \text{ façons.}$$

**b)** Cette fois, seul compte le groupe des trois libérés. Un même groupe de trois prisonniers $A$, $B$, $C$ a été compté plusieurs fois en a), une fois pour chaque façon de les ranger dans l'ordre petit-déjeuner, déjeuner, dîner : $3$ choix pour le premier, $2$ pour le deuxième, $1$ pour le dernier, soit $3 \times 2 \times 1 = 6$ fois.

Le nombre de groupes de trois est donc

$$13\,800 : 6 = 2\,300.$$

**Réponse.** a) $13\,800$ façons. b) $2\,300$ façons.

## Going further

Ce passage de a) à b), « compter avec l'ordre, puis diviser par le nombre d'ordres », est la manière la plus naturelle de compter les choix d'un groupe. Le nombre trouvé en b) se note $\binom{25}{3}$ au lycée.
