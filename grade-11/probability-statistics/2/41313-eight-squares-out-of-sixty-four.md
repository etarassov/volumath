---
id: "41313"
title: "Une grille de loto : huit cases sur soixante-quatre"
grade: 11
theme: probability-statistics
difficulty: 2
duration_min: 20
tags: [probabilite, combinaisons, coefficients-binomiaux, denombrement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73608 ; журнал «Квант», 1971, № 3, задача М73"
  url: "https://problems.ru/view_problem_details_new.php?id=73608"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/73608.html"
---

## Statement

Sur un ticket de loto, on doit cocher $8$ cases parmi $64$. Lors du tirage, on choisit à son tour
$8$ cases parmi les $64$, tous les choix possibles étant équiprobables.

Quelle est la probabilité que, parmi les cases cochées sur le ticket, on retrouve dans le tirage

a) exactement $4$ cases ?  b) exactement $5$ cases ?  c) les $8$ cases ?

## Hints

1. Combien y a-t-il de tirages possibles en tout ?
2. Un tirage qui contient exactement $k$ cases cochées est formé de $k$ cases parmi les $8$
   cochées et de $8 - k$ cases parmi les $56$ autres.
3. Utilise le principe multiplicatif pour compter ces tirages, puis divise.

## Solution

Le tirage est un ensemble de $8$ cases parmi $64$ : il y a $\binom{64}{8} = 4\,426\,165\,368$
tirages équiprobables.

Fixons le ticket. Un tirage contient exactement $k$ cases cochées quand il est formé de $k$ cases
choisies parmi les $8$ cases cochées et de $8 - k$ cases choisies parmi les $56$ cases non
cochées. Ces deux choix sont indépendants, donc le nombre de tels tirages est
$\binom{8}{k}\binom{56}{8-k}$, et la probabilité vaut

$$p_k = \frac{\binom{8}{k}\binom{56}{8-k}}{\binom{64}{8}}.$$

**a)** $k = 4$ : $\binom{8}{4}\binom{56}{4} = 70 \times 367\,290 = 25\,710\,300$, donc

$$p_4 = \frac{25\,710\,300}{4\,426\,165\,368} = \frac{714\,175}{122\,949\,038} \approx \text{0,0058}.$$

**b)** $k = 5$ : $\binom{8}{5}\binom{56}{3} = 56 \times 27\,720 = 1\,552\,320$, donc

$$p_5 = \frac{1\,552\,320}{4\,426\,165\,368} = \frac{21\,560}{61\,474\,519} \approx \text{0,00035}.$$

**c)** $k = 8$ : un seul tirage convient, celui qui reproduit le ticket :

$$p_8 = \frac{1}{4\,426\,165\,368} \approx \text{2,3} \times 10^{-10}.$$

**Réponses : a) environ $\text{0,58}\,\%$ ; b) environ $\text{0,035}\,\%$ ; c) une chance sur
$4\,426\,165\,368$.**
