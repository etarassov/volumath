---
id: "41656"
title: "Combien d'épisodes peut durer un feuilleton de vingt héros ?"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, maximum, majoration, construction, double-comptage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35296 (la page ne donne pas d'autre source). Énoncé précisé : chaque épisode apporte une information nouvelle et vraie à un héros"
  url: "https://problems.ru/view_problem_details_new.php?id=35296"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35296.html"
---

## Statement

Dans un feuilleton, il y a $20$ héros et un Secret. À chaque épisode, il se passe exactement une des trois choses suivantes :

- un héros apprend le Secret ;
- un héros apprend qu'un autre héros précis **connaît** le Secret ;
- un héros apprend qu'un autre héros précis **ne connaît pas** le Secret.

Ce qu'un héros apprend est toujours vrai à ce moment-là, et il n'apprend jamais deux fois la même chose.

Quel est le plus grand nombre possible d'épisodes ?

## Hints

1. Combien de choses différentes un même héros peut-il apprendre au maximum ?
2. Cela donne une borne pour le nombre total d'épisodes. Est-elle atteignable ?
3. Pour la construction, jouez sur l'ordre : certaines informations ne sont vraies qu'au début, d'autres qu'à la fin.

## Solution

**Borne supérieure.** Un héros donné peut apprendre :

- le Secret : $1$ fois ;
- pour chacun des $19$ autres héros, qu'il ne connaît pas le Secret : $19$ choses ;
- pour chacun des $19$ autres héros, qu'il connaît le Secret : $19$ autres choses.

Cela fait $1 + 19 + 19 = 39$ choses en tout. Chaque épisode apporte une information à un seul héros, et chaque héros en reçoit au plus $39$ : le feuilleton dure au plus $20 \times 39 = 780$ épisodes.

**Construction.** Au début, personne ne connaît le Secret.

1. Pendant $380$ épisodes, pour chaque couple ordonné $(A, B)$ de héros distincts ($20 \times 19 = 380$ couples), $A$ apprend que $B$ ne connaît pas le Secret : c'est vrai à ce moment.
2. Pendant $20$ épisodes, les héros apprennent un par un le Secret.
3. Pendant $380$ épisodes, pour chaque couple ordonné $(A, B)$, $A$ apprend que $B$ connaît le Secret : c'est maintenant vrai.

Chaque épisode apporte une information nouvelle, et il y en a $380 + 20 + 380 = 780$.

**Le feuilleton peut durer au plus $780$ épisodes.**
