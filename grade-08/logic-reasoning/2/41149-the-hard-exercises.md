---
id: "41149"
title: "Les exercices difficiles"
grade: 8
theme: logic-reasoning
difficulty: 2
duration_min: 15
tags: [negation, quantificateurs, contre-exemple]
adapted_from: null
see_also: ["41143", "41144"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, feuille « Construire des négations » (A. A. Pronina), adaptation française"
  reference: "Fiche élève « Construire des négations », bonus 2 ; corrigé dans le guide de l'animateur"
  url: ""
  original_language: "fr"
  local_copy: "seances/group1/2026-12-05/eleves.pdf"
---

## Statement

Après un contrôle, un professeur regarde les copies et affirme : « Il existe au moins un élève qui a réussi tous les exercices difficiles. »

**a)** Formuler précisément la négation de cette affirmation, sans utiliser « Il est faux que... ».

**b)** On suppose maintenant que l'affirmation du professeur est **fausse**, mais que **chaque exercice difficile a été réussi par au moins un élève**. Est-ce possible ? Si oui, construire un exemple avec le plus petit nombre possible d'élèves et d'exercices difficiles.

## Hints

1. Pour a), « il existe un élève » devient « chaque élève », et « tous les exercices » devient « au moins un exercice ... pas ».
2. Pour b), fais un tableau : une ligne par élève, une colonne par exercice difficile.
3. Avec un seul élève, ou un seul exercice difficile, est-ce possible ?

## Solution

**a)** « Chaque élève a raté au moins un exercice difficile. » Autrement dit : pour chaque élève, il existe au moins un exercice difficile qu'il n'a pas réussi.

**b)** **Oui, c'est possible**, avec 2 élèves et 2 exercices difficiles. Alice réussit l'exercice A et rate l'exercice B ; Bruno réussit l'exercice B et rate l'exercice A.

| | Exercice A | Exercice B |
|---|---|---|
| Alice | réussi | raté |
| Bruno | raté | réussi |

Aucun élève n'a réussi tous les exercices difficiles, donc l'affirmation du professeur est fausse. Mais chaque exercice difficile a été réussi par au moins un élève.

On ne peut pas faire plus petit.

- Avec un seul élève : chaque exercice difficile a été réussi par quelqu'un, donc par cet élève, qui a alors tout réussi. L'affirmation du professeur serait vraie.
- Avec un seul exercice difficile : il a été réussi par un élève, et cet élève a réussi tous les exercices difficiles, puisqu'il n'y en a qu'un. L'affirmation serait encore vraie.

Il faut donc au moins 2 élèves et au moins 2 exercices difficiles, et l'exemple ci-dessus en utilise exactement 2 de chaque.
