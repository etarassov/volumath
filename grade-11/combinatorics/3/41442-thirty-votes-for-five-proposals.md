---
id: "41442"
title: "Trente votes pour cinq propositions"
grade: 11
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [denombrement, combinaisons-avec-repetition, coefficients-binomiaux, reformulation]
adapted_from: null
see_also: ["41204", "41443"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30723 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 37"
  url: "https://problems.ru/view_problem_details_new.php?id=30723"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30723.html"
---

## Statement

$30$ personnes votent sur cinq propositions. Chacune vote pour **une seule** proposition, et l'on ne retient que le nombre de voix obtenues par chaque proposition (pas qui a voté pour quoi).

Combien de résultats de vote différents peut-on obtenir ?

## Hints

1. Un résultat est une liste de cinq nombres entiers positifs ou nuls dont la somme est $30$.
2. Aligne $30$ jetons et sépare-les en cinq groupes (les voix de chaque proposition) à l'aide de cloisons.
3. Combien faut-il de cloisons, et combien y a-t-il de façons de choisir leur place parmi toutes les positions de la rangée ?

## Solution

Un résultat est un $5$-uplet $(a_1, \ldots, a_5)$ d'entiers positifs ou nuls avec $a_1 + \cdots + a_5 = 30$ ($a_i$ est le nombre de voix de la proposition $i$).

Représentons un résultat par une rangée de $30$ étoiles $\star$ et de $4$ barres $|$ : les étoiles avant la première barre sont les voix de la proposition $1$, celles entre la première et la deuxième barre sont celles de la proposition $2$, etc. Par exemple, $\star\star|\;|\star\star\star|\ldots$ signifie que la proposition $1$ a $2$ voix, la proposition $2$ en a $0$, la proposition $3$ en a $3$, etc. (un groupe vide est permis).

Réciproquement, toute rangée de $34$ symboles contenant $30$ étoiles et $4$ barres donne un résultat. Il y a donc autant de résultats que de rangées, c'est-à-dire que de façons de choisir les $4$ places des barres parmi $34$ :
$$\binom{34}{4} = \frac{34 \times 33 \times 32 \times 31}{24} = 46\,376.$$

**Il y a $\binom{34}{4} = 46\,376$ résultats possibles.**
