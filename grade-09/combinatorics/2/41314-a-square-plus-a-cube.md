---
id: "41314"
title: "Un carré plus un cube, jusqu'à un million"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [denombrement, majoration, carres, principe-multiplicatif]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109631 ; Всероссийская олимпиада по математике, 1996, заключительный этап, 9 класс, задача 96.5.9.1 (автор Голованов А.С.)"
  url: "https://problems.ru/view_problem_details_new.php?id=109631"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109631.html"
---

## Statement

Parmi les entiers de $1$ à $1\,000\,000$, lesquels sont les plus nombreux : ceux qui s'écrivent
comme la somme d'un carré parfait et d'un cube parfait, ou ceux qui ne s'écrivent pas ainsi ?

(On écrit $n = k^2 + m^3$ avec $k$ et $m$ entiers naturels non nuls.)

## Hints

1. Si $n = k^2 + m^3 \le 1\,000\,000$, jusqu'où peuvent aller $k$ et $m$ ?
2. Chaque nombre de la première catégorie provient d'au moins un couple $(k, m)$. Combien y a-t-il
   de couples possibles au maximum ?
3. Compare ce nombre avec la moitié d'un million.

## Solution

Supposons $n = k^2 + m^3$ avec $n \le 10^6$. Alors $k^2 \le 10^6$, donc $k \le 1\,000$, et
$m^3 \le 10^6$, donc $m \le 100$.

Chaque nombre qui s'écrit comme somme d'un carré et d'un cube provient d'au moins un couple
$(k, m)$ avec $1 \le k \le 1\,000$ et $1 \le m \le 100$. Or il n'y a que

$$1\,000 \times 100 = 100\,000$$

tels couples. Il y a donc **au plus $100\,000$** nombres de la première catégorie (en réalité
moins, car certains couples donnent un nombre trop grand et deux couples différents peuvent
donner le même nombre).

Il reste au moins $1\,000\,000 - 100\,000 = 900\,000$ nombres qui ne s'écrivent pas ainsi.

**Les nombres qui ne sont pas somme d'un carré et d'un cube sont bien plus nombreux.**

## Going further

Un calcul à l'ordinateur montre qu'il y a exactement $76\,272$ entiers de $1$ à $10^6$ qui
s'écrivent $k^2 + m^3$ avec $k, m \ge 1$. L'argument ne demande pas de les compter : il suffit
de voir qu'il y a beaucoup moins de couples que de nombres.
