---
id: "41638"
title: "Quatre boules tirées, toutes blanches"
grade: 10
theme: probability-statistics
difficulty: 2
duration_min: 12
tags: [probabilites, denombrement, combinaisons, tirage-sans-remise]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60428 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 3, задача 02.094"
  url: "https://problems.ru/view_problem_details_new.php?id=60428"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60428.html"
---

## Statement

Une urne contient $10$ boules blanches et $15$ boules noires. On tire quatre boules en même temps, au hasard.

Quelle est la probabilité que les quatre boules tirées soient blanches ?

## Hints

1. Combien y a-t-il de tirages possibles de quatre boules parmi $25$ ?
2. Combien de ces tirages ne contiennent que des boules blanches ?
3. Autre façon : tirez les boules l'une après l'autre. Quelle est la probabilité que la première soit blanche ? et la deuxième, sachant que la première l'était ?

## Solution

Tous les tirages de quatre boules ont la même probabilité.

*Cas possibles.* Le nombre de façons de choisir $4$ boules parmi $25$ est
$$\binom{25}{4} = \frac{25 \times 24 \times 23 \times 22}{4 \times 3 \times 2 \times 1} = 12\,650 .$$

*Cas favorables.* Il s'agit de choisir $4$ boules parmi les $10$ blanches :
$$\binom{10}{4} = \frac{10 \times 9 \times 8 \times 7}{4 \times 3 \times 2 \times 1} = 210 .$$

La probabilité est donc $\frac{210}{12\,650} = \frac{21}{1\,265}$, soit environ 1,7 %.

*Contrôle par un tirage successif.* La probabilité que la première boule soit blanche est $\frac{10}{25}$, puis celle de la deuxième, sachant cela, $\frac{9}{24}$, puis $\frac{8}{23}$, puis $\frac{7}{22}$ :
$$\frac{10}{25} \times \frac{9}{24} \times \frac{8}{23} \times \frac{7}{22} = \frac{5\,040}{303\,600} = \frac{21}{1\,265} .$$

**La probabilité est $\frac{21}{1\,265}$.**
