---
id: "41443"
title: "Élire un représentant : vote public ou vote secret"
grade: 11
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, combinaisons-avec-repetition, coefficients-binomiaux, principe-multiplicatif]
adapted_from: null
see_also: ["41442"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30730 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 44"
  url: "https://problems.ru/view_problem_details_new.php?id=30730"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30730.html"
---

## Statement

Une association de $n$ membres élit l'un de ses membres comme représentant. Chaque membre vote pour exactement un membre (éventuellement lui-même).

a) De combien de façons le vote peut-il se dérouler s'il est **public** (on retient qui a voté pour qui) ?

b) Même question si le vote est **secret** : on ne retient que le nombre de voix obtenues par chaque candidat, pas qui a voté pour qui.

## Hints

1. a) Chaque membre fait son choix indépendamment des autres.
2. b) Un résultat est une liste de $n$ nombres entiers positifs ou nuls dont la somme est $n$. Pense à ranger les $n$ voix et des cloisons qui les séparent.
3. b) Combien faut-il de cloisons pour séparer les voix de $n$ candidats ?

## Solution

a) Chacun des $n$ membres choisit un des $n$ membres, sans que ces choix s'influencent : par le principe multiplicatif, il y a
$$\underbrace{n \times n \times \cdots \times n}_{n \text{ fois}} = n^n$$
façons.

b) Un résultat est une liste $(a_1, \ldots, a_n)$ d'entiers positifs ou nuls ($a_i$ voix pour le membre $i$) de somme $n$. On la représente par une rangée de $n$ étoiles (les voix) et de $n - 1$ barres (les cloisons entre candidats consécutifs), comme dans
$$\star\star\,|\,|\,\star\,|\,\ldots$$
Toute rangée de $n + (n-1) = 2n - 1$ symboles avec $n$ étoiles et $n - 1$ barres donne un résultat, et réciproquement. Le nombre de résultats est le nombre de façons de choisir les $n$ places des étoiles parmi $2n - 1$ :
$$\binom{2n-1}{n}.$$

Vérification pour $n = 2$ : a) $2^2 = 4$ façons ; b) $\binom{3}{2} = 3$ résultats, à savoir $2$–$0$, $1$–$1$ et $0$–$2$.

**Réponses : a) $n^n$ ; b) $\binom{2n-1}{n}$.**
