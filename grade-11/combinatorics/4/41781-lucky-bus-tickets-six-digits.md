---
id: "41781"
title: "Les billets de bus « heureux » à six chiffres"
grade: 11
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [denombrement, bijection, inclusion-exclusion, coefficients-binomiaux, complementaire]
adapted_from: null
see_also: ["41204"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61498 ; Алфутова Н. Б., Устинов А. В., «Алгебра и теория чисел» (МЦНМО, 2002), гл. 11 «Последовательности и ряды», § 3 «Производящие функции», задачи 11.71-72"
  url: "https://problems.ru/view_problem_details_new.php?id=61498"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61498.html"
---

## Statement

Un billet de bus porte un numéro à six chiffres, de $000000$ à $999999$ (il y a donc $1\,000\,000$ billets). On dit qu'un billet est **heureux** si la somme de ses trois premiers chiffres est égale à la somme de ses trois derniers chiffres. Par exemple, $123\,114$ est heureux, car $1 + 2 + 3 = 6 = 1 + 1 + 4$.

Combien y a-t-il de billets heureux ?

## Hints

1. Remplacez chacun des trois derniers chiffres $d$ par $9 - d$. Que devient la condition « les deux sommes sont égales » ?
2. On compte donc les six chiffres $a_1, \ldots, a_6$ de somme $27$. Combien y a-t-il de solutions entières de $a_1 + \cdots + a_6 = 27$ si on oublie que chaque $a_i \leqslant 9$ ?
3. Retirez ensuite les solutions où un chiffre dépasse $9$, avec le principe d'inclusion-exclusion.

## Solution

**Une bijection.** Un billet $a_1a_2a_3a_4a_5a_6$ est heureux si $a_1 + a_2 + a_3 = a_4 + a_5 + a_6$. Remplaçons chacun des trois derniers chiffres $a$ par $9 - a$ (c'est encore un chiffre, et cette opération est sa propre inverse). Si $b_i = 9 - a_i$ pour $i = 4, 5, 6$, la condition devient
$$a_1 + a_2 + a_3 = (9 - b_4) + (9 - b_5) + (9 - b_6) = 27 - (b_4 + b_5 + b_6),$$
c'est-à-dire
$$a_1 + a_2 + a_3 + b_4 + b_5 + b_6 = 27.$$
Il y a donc autant de billets heureux que de suites de six chiffres $(x_1, \ldots, x_6)$, chacun entre $0$ et $9$, de somme $27$.

**Comptage sans la contrainte « $\leqslant 9$ ».** Les solutions en entiers positifs ou nuls de $x_1 + \cdots + x_6 = 27$ sont au nombre de $\binom{27 + 5}{5} = \binom{32}{5} = 201\,376$ (barres et étoiles).

**Inclusion-exclusion.** Il faut retirer celles où l'un des $x_i$ vaut au moins $10$.

- Pour un $x_i$ donné $\geqslant 10$, on pose $x_i = 10 + y_i$ ; il reste à résoudre une équation de somme $17$ : $\binom{22}{5} = 26\,334$ solutions. Il y a $6$ choix de $i$ : $6 \times 26\,334 = 158\,004$.
- Pour deux $x_i, x_j \geqslant 10$ : une équation de somme $7$ : $\binom{12}{5} = 792$ solutions, et $\binom{6}{2} = 15$ choix de la paire : $15 \times 792 = 11\,880$.
- Pour trois d'entre eux $\geqslant 10$, la somme dépasserait $30 > 27$ : aucune solution.

Le nombre de billets heureux est donc
$$201\,376 - 158\,004 + 11\,880 = 55\,252.$$

**Réponse : $55\,252$ billets heureux.**
