---
id: "41245"
title: "Une équipe de cinq avec au plus trois garçons"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [denombrement, combinaisons, disjonction-de-cas, complementaire]
adapted_from: null
see_also: ["41246", "41248", "41637"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30700 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 14 (solution rédigée ici, la source n'en donne pas)"
  url: "https://problems.ru/view_problem_details_new.php?id=30700"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30700.html"
---

## Statement

Dans un club il y a $12$ filles et $10$ garçons. On veut former une équipe de cinq personnes
comportant **au plus trois garçons**. De combien de façons peut-on le faire ?

(Pour choisir $k$ personnes parmi $n$, sans tenir compte de l'ordre, il y a
$\binom{n}{k} = \dfrac{n(n-1)\cdots(n-k+1)}{k(k-1)\cdots 1}$ choix.)

## Hints

1. « Au plus trois garçons » veut dire $0$, $1$, $2$ ou $3$ garçons. Combien de filles dans chaque cas ?
2. Pour chaque nombre de garçons, choisis les garçons, puis les filles, et multiplie.
3. Une autre voie : compter toutes les équipes, puis retirer celles qui ont quatre ou cinq garçons.

## Solution

**Par disjonction de cas.** Si l'équipe a $j$ garçons, elle a $5 - j$ filles : il y a
$\binom{10}{j} \times \binom{12}{5-j}$ équipes.

| garçons | filles | équipes |
|---|---|---|
| $0$ | $5$ | $\binom{12}{5} = 792$ |
| $1$ | $4$ | $10 \times \binom{12}{4} = 10 \times 495 = 4950$ |
| $2$ | $3$ | $45 \times \binom{12}{3} = 45 \times 220 = 9900$ |
| $3$ | $2$ | $120 \times \binom{12}{2} = 120 \times 66 = 7920$ |

Les quatre cas s'excluent, on additionne :
$$792 + 4950 + 9900 + 7920 = 23\,562 .$$

**Par le complémentaire (vérification).** Il y a $\binom{22}{5} = 26\,334$ équipes en tout. Celles qui
ont plus de trois garçons en ont quatre (avec une fille) ou cinq :
$\binom{10}{4} \times 12 + \binom{10}{5} = 210 \times 12 + 252 = 2772$. Alors
$26\,334 - 2772 = 23\,562$.

**Il y a $23\,562$ équipes possibles.**
