---
id: "41823"
title: "Parcourir chaque route exactement deux fois"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, chemin-eulerien, connexite, parite, demonstration]
adapted_from: null
see_also: ["41822", "41914"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31096 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 28"
  url: "https://problems.ru/view_problem_details_new.php?id=31096"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31096.html"
---

## Statement

Dans un pays, certaines villes sont reliées par des routes, et l'on peut aller de n'importe quelle ville à n'importe quelle autre. Montrer qu'on peut faire un trajet qui emprunte **chaque route exactement deux fois**.

## Hints

1. Que se passe-t-il si l'on remplace chaque route par deux routes parallèles ?
2. Regarde la parité du nombre de routes qui aboutissent à chaque ville dans le nouveau réseau.

## Solution

> **Théorème d'Euler (admis ici, démontré dans l'exercice « Parcourir chaque route une fois »).** Dans un réseau **connexe** (on peut aller de n'importe quel carrefour à n'importe quel autre) où, à chaque carrefour, aboutit un nombre **pair** de routes, il existe un circuit fermé qui emprunte **chaque route exactement une fois**.

Remplaçons chaque route par **deux** routes parallèles qui relient les mêmes villes. Le réseau obtenu est encore connexe. De plus, en chaque ville, le nombre de routes est devenu le **double** de ce qu'il était : c'est un nombre pair.

D'après le théorème d'Euler, il existe un circuit qui emprunte chaque route du nouveau réseau exactement une fois. Dans le réseau d'origine, ce circuit emprunte chaque route exactement **deux fois** (une fois pour chaque exemplaire).

**Conclusion :** le trajet cherché existe.
