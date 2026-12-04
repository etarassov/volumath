---
id: "41145"
title: "Le filtre à nombres"
grade: 8
theme: logic-reasoning
difficulty: 2
duration_min: 15
tags: [negation, chiffres, denombrement]
adapted_from: null
see_also: ["41146", "41147", "41148"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, feuille « Construire des négations » (A. A. Pronina), adaptation française"
  reference: "Fiche élève « Construire des négations », exercice 4 ; corrigé dans le guide de l'animateur (réponse 11, vérifiée)"
  url: ""
  original_language: "fr"
  local_copy: "seances/group1/2026-12-05/eleves.pdf"
---

## Statement

Combien existe-t-il de nombres entiers à 3 chiffres pour lesquels les **trois** affirmations suivantes sont **toutes fausses** ?

1. « Ce nombre contient le chiffre 0 et le chiffre 4. »
2. « Tous les chiffres pairs de ce nombre sont égaux à 0. »
3. « Ce nombre est strictement supérieur à 123. »

## Hints

1. Écris d'abord la négation de chaque affirmation, en français clair. Les trois négations doivent être vraies en même temps.
2. La troisième négation réduit beaucoup la recherche : il ne reste que les nombres de 100 à 123.
3. Pour la deuxième : quand l'affirmation 2 est-elle fausse ? Pense au nombre 113, qui n'a aucun chiffre pair.

## Solution

**Réponse : 11 nombres.**

On écrit la négation de chaque affirmation. Le nombre cherché doit vérifier les trois à la fois.

1. Il ne contient pas à la fois le 0 et le 4.
2. Il contient au moins un chiffre pair qui n'est pas 0, c'est-à-dire un 2, un 4, un 6 ou un 8.
3. Il est inférieur ou égal à 123.

Un mot sur la deuxième. Un nombre comme 113 n'a aucun chiffre pair, donc aucun chiffre pair différent de 0 : l'affirmation 2 est vraie pour lui, et il est éliminé. Seul un chiffre 2, 4, 6 ou 8 rend l'affirmation 2 fausse.

Il reste à parcourir les nombres de 100 à 123.

- De 100 à 109 : il faut un chiffre des unités parmi 2, 4, 6, 8. Le nombre 104 contient 0 et 4, il est éliminé. Restent **102, 106, 108** : 3 nombres.
- De 110 à 119 : de même, **112, 114, 116, 118** : 4 nombres (aucun ne contient de 0).
- De 120 à 123 : tous contiennent un 2 et aucun ne contient de 4, donc **120, 121, 122, 123** conviennent : 4 nombres.

Au total, $3 + 4 + 4 = 11$ nombres.
