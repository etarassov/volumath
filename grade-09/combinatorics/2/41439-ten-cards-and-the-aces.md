---
id: "41439"
title: "Dix cartes et les as"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, combinaisons, complementaire, cartes]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30703 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 17"
  url: "https://problems.ru/view_problem_details_new.php?id=30703"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30703.html"
---

## Statement

On choisit $10$ cartes dans un jeu complet de $52$ cartes (qui contient $4$ as). De combien de façons peut-on les choisir pour que

a) il y ait **exactement un** as parmi elles ?

b) il y ait **au moins un** as parmi elles ?

## Hints

1. a) Choisis d'abord l'as, puis les neuf autres cartes : parmi quelles cartes ?
2. b) « Au moins un as » est le contraire de « aucun as ». Combien de choix sans aucun as ?

## Solution

On note $\binom{n}{k}$ le nombre de façons de choisir $k$ cartes parmi $n$, sans ordre.

a) L'as se choisit de $4$ façons. Les $9$ autres cartes ne doivent pas être des as : on les choisit parmi les $52 - 4 = 48$ cartes qui ne sont pas des as, soit $\binom{48}{9}$ façons. Au total :
$$4 \binom{48}{9}.$$

b) Il y a $\binom{52}{10}$ façons de choisir $10$ cartes, sans condition. Celles qui ne contiennent aucun as se choisissent parmi les $48$ autres cartes : $\binom{48}{10}$. Les autres contiennent au moins un as :
$$\binom{52}{10} - \binom{48}{10}.$$

**Réponses : a) $4\binom{48}{9}$ ; b) $\binom{52}{10} - \binom{48}{10}$.**

(Numériquement : $6\,708\,426\,560$ pour a) et $9\,279\,308\,324$ pour b).)
