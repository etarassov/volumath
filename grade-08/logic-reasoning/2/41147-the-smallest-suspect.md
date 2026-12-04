---
id: "41147"
title: "Le plus petit suspect"
grade: 8
theme: logic-reasoning
difficulty: 2
duration_min: 10
tags: [negation, chiffres, minimum]
adapted_from: null
see_also: ["41145", "41146", "41148"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, feuille « Construire des négations » (A. A. Pronina), adaptation française"
  reference: "Fiche élève « Construire des négations », exercice 6 ; corrigé dans le guide de l'animateur (réponse 134, vérifiée par ordinateur pour toutes les façons de lire la phrase)"
  url: ""
  original_language: "fr"
  local_copy: "seances/group1/2026-12-05/eleves.pdf"
---

## Statement

Quel est le plus petit nombre entier à 3 chiffres pour lequel l'affirmation suivante est fausse ?

« Ce nombre contient le chiffre 2 ou contient le chiffre 1, et ce nombre ne contient pas le chiffre 3 ou ne contient pas le chiffre 4. »

## Hints

1. L'affirmation a la forme « ($A$ ou $B$) et ($C$ ou $D$) ». Écris sa négation.
2. La négation est vraie dans deux cas. Cherche le plus petit nombre dans chaque cas.
3. Tous les nombres de 100 à 199 contiennent un 1. Lesquels contiennent aussi un 3 et un 4 ?

## Solution

**Réponse : 134.**

L'affirmation est de la forme

« (contient 2 **ou** contient 1) **et** (pas de 3 **ou** pas de 4) ».

La négation d'un « et » est un « ou », et celle d'un « ou » est un « et ». La négation est donc

« (pas de 2 **et** pas de 1) **ou** (contient 3 **et** contient 4) ».

Le nombre cherché est dans l'un des deux cas.

- Sans 1 ni 2 : le chiffre des centaines vaut au moins 3, et le plus petit tel nombre est 300.
- Avec un 3 et un 4 : le plus petit est 134. En effet, un nombre plus petit commence par 1, et il lui faut encore un 3 et un 4, donc ses deux derniers chiffres sont 3 et 4, et 134 est le plus petit des deux ordres.

Le plus petit des deux est **134**. Vérification : 134 contient un 1, mais aussi un 3 et un 4, donc la seconde partie de l'affirmation, « pas de 3 ou pas de 4 », est fausse, et l'affirmation entière aussi.

## Going further

1. La phrase peut se lire de plusieurs façons, selon l'endroit où l'on place les parenthèses. On peut vérifier que la réponse reste 134 pour toutes ces lectures. Pourquoi les mathématiciens écrivent-ils des parenthèses ?
