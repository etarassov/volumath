---
id: "41237"
title: "Au moins un chiffre 8"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, complementaire, principe-multiplicatif, chiffres]
adapted_from: null
see_also: ["41238", "41305"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35044 ; источник на сайте не указан"
  url: "https://problems.ru/view_problem_details_new.php?id=35044"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35044.html"
---

## Statement

Combien y a-t-il de nombres à cinq chiffres dont l'écriture décimale contient **au moins un** chiffre
$8$ ?

## Hints

1. Compter directement les nombres qui contiennent un $8$ oblige à séparer beaucoup de cas : un seul $8$, deux, trois…
2. Compte plutôt tous les nombres à cinq chiffres, puis ceux qui ne contiennent **aucun** $8$.
3. Dans un nombre sans $8$, le premier chiffre ne peut être ni $0$ ni $8$.

## Solution

Il y a $90\,000$ nombres à cinq chiffres : de $10\,000$ à $99\,999$.

Comptons ceux qui ne contiennent **aucun** chiffre $8$.

- Le premier chiffre n'est ni $0$ ni $8$ : $8$ choix.
- Chacun des quatre autres chiffres est l'un des dix chiffres, sauf le $8$ : $9$ choix.

Il y a donc $8 \times 9^4 = 8 \times 6561 = 52\,488$ nombres sans chiffre $8$.

Tout nombre à cinq chiffres contient un $8$ ou n'en contient pas, d'où
$$90\,000 - 52\,488 = 37\,512 .$$

**Il y a $37\,512$ nombres à cinq chiffres qui contiennent au moins un chiffre $8$.**

## Going further

Combien y a-t-il de nombres à cinq chiffres qui contiennent exactement un chiffre $8$ ?
