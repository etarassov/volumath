---
id: "41148"
title: "Le coffre-fort logique"
grade: 8
theme: logic-reasoning
difficulty: 3
duration_min: 15
tags: [negation, chiffres, somme-des-chiffres, minimum]
adapted_from: null
see_also: ["41145", "41147"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, feuille « Construire des négations » (A. A. Pronina), adaptation française"
  reference: "Fiche élève « Construire des négations », bonus 1 ; corrigé dans le guide de l'animateur (réponse 137, vérifiée)"
  url: ""
  original_language: "fr"
  local_copy: "seances/group1/2026-12-05/eleves.pdf"
---

## Statement

Un coffre-fort s'ouvre avec un code : un nombre entier à **3 chiffres tous distincts**, entre 100 et 999. On sait que les deux affirmations suivantes sont **toutes les deux fausses** :

1. « La somme des trois chiffres est inférieure ou égale à 10, ou le code est un nombre pair. »
2. « Le code contient le chiffre 9, ou aucun de ses chiffres n'est égal à 1. »

Quel est le plus petit code possible ?

## Hints

1. Écris la négation de chaque affirmation. Le code doit vérifier quatre conditions en même temps.
2. Le code contient un 1. Où le placer pour que le nombre soit le plus petit possible ?
3. Avec un 1 en tête, cherche le plus petit chiffre des dizaines qui laisse un chiffre des unités possible.

## Solution

**Réponse : 137.**

Les négations des deux affirmations :

1. la somme des chiffres est strictement supérieure à 10, donc au moins 11, **et** le code est impair ;
2. le code ne contient pas de 9 **et** contient au moins un 1.

Le code a donc des chiffres distincts, une somme d'au moins 11, se termine par 1, 3, 5, 7 ou 9, ne contient pas de 9 et contient un 1.

Le chiffre des centaines vaut au moins 1. On va voir qu'il existe un code qui commence par 1, donc le plus petit code commence par 1. Notons $d$ son chiffre des dizaines et $u$ son chiffre des unités. Ils sont différents de 1 (les chiffres sont distincts) et de 9, $u$ est impair, donc $u$ vaut 3, 5 ou 7, et $1 + d + u \geq 11$, soit $d + u \geq 10$.

- Si $d = 0$ : il faudrait $u \geq 10$, impossible.
- Si $d = 2$ : il faudrait $u \geq 8$, et $u$ vaut au plus 7. Impossible.
- Si $d = 3$ : il faut $u \geq 7$, donc $u = 7$.

Le plus petit code est donc **137**. Vérification : ses chiffres sont distincts, $1 + 3 + 7 = 11 > 10$, il est impair, il ne contient pas de 9 et il contient un 1. Les deux affirmations sont bien fausses.
