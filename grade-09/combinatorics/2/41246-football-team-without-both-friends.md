---
id: "41246"
title: "Une équipe de football sans les deux amis ensemble"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [denombrement, combinaisons, disjonction-de-cas, complementaire]
adapted_from: null
see_also: ["41245", "41637"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30698 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 12 (la source ne donne que la formule de la réponse)"
  url: "https://problems.ru/view_problem_details_new.php?id=30698"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30698.html"
---

## Statement

Une classe compte $31$ élèves, parmi lesquels Pierre et Paul. On veut former une équipe de football
de $11$ joueurs, de sorte que Pierre et Paul **ne jouent pas tous les deux**.

De combien de façons peut-on former cette équipe ? Donne la réponse avec des coefficients
binomiaux, puis sa valeur.

## Hints

1. Il y a trois sortes d'équipes acceptables : avec Pierre seul, avec Paul seul, avec aucun des deux. Combien d'élèves reste-t-il à choisir dans chaque cas, et parmi combien ?
2. Autre voie : compte toutes les équipes de $11$ élèves, puis celles qui contiennent à la fois Pierre et Paul.

## Solution

**Première méthode : trois cas.**

- Ni Pierre ni Paul : on choisit $11$ joueurs parmi les $29$ autres élèves : $\binom{29}{11}$.
- Pierre mais pas Paul : il reste $10$ places à remplir parmi les $29$ autres élèves : $\binom{29}{10}$.
- Paul mais pas Pierre : de même $\binom{29}{10}$.

Le nombre d'équipes est $\binom{29}{11} + 2\binom{29}{10}$.

**Seconde méthode : le complémentaire.** Il y a $\binom{31}{11}$ équipes en tout. Celles qui contiennent
Pierre **et** Paul se complètent par $9$ joueurs choisis parmi les $29$ autres : $\binom{29}{9}$. Le
nombre cherché est donc $\binom{31}{11} - \binom{29}{9}$.

Les deux expressions valent
$$\binom{31}{11} - \binom{29}{9} = 84\,672\,315 - 10\,015\,005 = 74\,657\,310 .$$

**Il y a $\binom{31}{11} - \binom{29}{9} = 74\,657\,310$ équipes possibles.**
