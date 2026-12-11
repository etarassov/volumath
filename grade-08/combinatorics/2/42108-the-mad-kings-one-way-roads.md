---
id: "42108"
title: "Le roi fou et ses routes à sens unique"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [graphe, tournoi, ordre, construction]
adapted_from: null
see_also: ["41451", "42130"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30821 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 43"
  url: "https://problems.ru/view_problem_details_new.php?id=30821"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30821.html"
---

## Statement

Dans un pays, chaque ville est reliée à chaque autre ville par une route. Le roi fou veut rendre toutes les routes à sens unique, de façon que, lorsqu'on quitte une ville, on ne puisse plus jamais y revenir en suivant les routes dans le sens autorisé (quel que soit le trajet choisi).

Est-ce possible ?

## Hints

1. Essayez avec $3$ villes, puis avec $4$.
2. Donnez un numéro à chaque ville. Comment orienter une route en fonction des numéros de ses deux villes ?

## Solution

**Oui, c'est possible.** Numérotons les villes $1, 2, 3, \ldots, n$. Rendons chaque route à sens unique **du plus petit numéro vers le plus grand**.

Quand on roule en respectant les sens, le numéro de la ville où l'on est augmente strictement à chaque route empruntée. On ne peut donc jamais revenir à une ville déjà quittée : son numéro serait plus petit que celui de la ville où l'on se trouve.

## Going further

De combien de façons le roi peut-il s'y prendre ? Voir l'exercice « Des routes à sens unique sans retour possible ».
