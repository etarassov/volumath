---
id: "41637"
title: "Une commission de huit personnes avec au moins un mathématicien"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 12
tags: [denombrement, combinaisons, complementaire, disjonction-de-cas]
adapted_from: null
see_also: ["41245", "41246"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60380 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 3, задача 02.046. La source ne donne ni solution ni réponse : le résultat 450 a été vérifié par un calcul indépendant"
  url: "https://problems.ru/view_problem_details_new.php?id=60380"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60380.html"
---

## Statement

Avec deux mathématiciens et dix économistes, on veut former une commission de huit personnes.

De combien de façons peut-on la former si elle doit comprendre **au moins un** mathématicien ?

## Hints

1. Combien y a-t-il de commissions de huit personnes sans aucune condition ?
2. Parmi elles, lesquelles ne vous conviennent pas ?
3. Compter « le contraire » est plus facile : combien de commissions ne contiennent que des économistes ?

## Solution

**Par le contraire.** Il y a $12$ personnes. Le nombre de façons de choisir $8$ personnes parmi $12$ est $\binom{12}{8}$ : choisir les $8$ qui entrent revient à choisir les $4$ qui restent dehors, donc
$$\binom{12}{8} = \binom{12}{4} = \frac{12 \times 11 \times 10 \times 9}{4 \times 3 \times 2 \times 1} = 495 .$$

Les commissions qui ne conviennent pas sont celles sans mathématicien, c'est-à-dire formées de $8$ économistes choisis parmi $10$ : $\binom{10}{8} = \binom{10}{2} = 45$.

Il y a donc $495 - 45 = 450$ commissions convenables.

**Vérification par disjonction de cas.** Avec exactement un mathématicien : $2$ choix pour lui et $\binom{10}{7} = 120$ choix des $7$ économistes, soit $240$. Avec les deux mathématiciens : $\binom{10}{6} = 210$ commissions. Et $240 + 210 = 450$.

**On peut former $450$ commissions.**
