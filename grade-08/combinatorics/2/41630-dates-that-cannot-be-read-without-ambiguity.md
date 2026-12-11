---
id: "41630"
title: "Des dates qu'on ne sait pas lire : jour-mois ou mois-jour ?"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 12
tags: [denombrement, principe-multiplicatif, complementaire, dates]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 102839 ; кружок МЦНМО, 7 класс, 2004/2005, занятие 21, задача 21.2. Le texte parle des États-Unis et de l'Europe ; il est transposé tel quel, la situation étant la même en France"
  url: "https://problems.ru/view_problem_details_new.php?id=102839"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/102839.html"
---

## Statement

En France, on écrit la date en commençant par le jour, puis le mois, puis l'année : le $3$ avril $2027$ s'écrit
$3/4/2027$. Aux États-Unis, on commence par le mois, puis le jour : la même date s'écrit $4/3/2027$.

Combien y a-t-il de jours dans une année dont la date, écrite avec des nombres, ne peut pas être lue de façon
certaine si on ne sait pas quelle convention a été utilisée ?

## Hints

1. Quand une écriture $a/b$ a-t-elle un sens dans les deux conventions ?
2. Les deux nombres doivent pouvoir être un numéro de mois.
3. Et si les deux nombres sont égaux, y a-t-il un doute ?

## Solution

Une écriture $a/b$ est lisible dans les deux conventions si $a$ et $b$ peuvent chacun être un numéro de
mois, c'est-à-dire si $1 \leq a \leq 12$ et $1 \leq b \leq 12$. (Tous les mois comptent au moins $28$ jours,
donc un nombre de $1$ à $12$ est toujours un numéro de jour valable.) Il y a $12 \times 12 = 144$ écritures de ce type.

Mais si $a = b$, par exemple $5/5$, les deux lectures donnent la même date : il n'y a aucun doute. Cela
retire $12$ écritures.

Reste $144 - 12 = 132$ écritures, et à chacune correspond un jour différent de l'année (deux écritures
différentes $a/b$ désignent deux dates différentes dans une même convention).

**Il y a $132$ jours dont la date est ambiguë.**
