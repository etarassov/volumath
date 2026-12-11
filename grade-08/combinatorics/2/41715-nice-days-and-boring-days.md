---
id: "41715"
title: "Les jours agréables et les jours ennuyeux"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [inclusion-exclusion, divisibilite, multiples, appariement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73627 ; журнал «Квант», 1971, № 7, задача М92"
  url: "https://problems.ru/view_problem_details_new.php?id=73627"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/73627.html"
---

## Statement

Pierre passe ses $90$ jours de vacances à la campagne. Il va se baigner au lac un jour sur deux, il va faire les courses un jour sur trois et il fait des maths un jour sur cinq. Le premier jour, il a fait les trois à la fois.

Un jour est **agréable** quand Pierre doit se baigner, mais ni faire les courses ni faire des maths. Un jour est **ennuyeux** quand il n'a rien de tout cela à faire.

Combien y a-t-il de jours agréables ? Et de jours ennuyeux ?

## Hints

1. Numérotez les jours de $0$ à $89$ plutôt que de $1$ à $90$ : que deviennent alors les trois activités ?
2. Un jour agréable porte un numéro pair qui n'est divisible ni par $3$ ni par $5$. Comptez d'abord les nombres pairs divisibles par $3$ ou par $5$, sans compter deux fois ceux qui sont divisibles par les deux.
3. Pour les jours ennuyeux, associez le jour $d$ au jour $d + 45$.

## Solution

Numérotons les jours de $0$ à $89$. Le jour $0$ est le premier jour, où Pierre fait tout. Il se baigne alors les jours de numéro pair, fait les courses les jours dont le numéro est multiple de $3$, et fait des maths les jours dont le numéro est multiple de $5$.

**Jours agréables.** Ce sont les numéros pairs de $0$ à $89$ qui ne sont divisibles ni par $3$ ni par $5$.

- Il y a $45$ nombres pairs de $0$ à $89$ : $0, 2, \ldots, 88$.
- Parmi eux, ceux qui sont multiples de $3$ sont les multiples de $6$ : $0, 6, \ldots, 84$, soit $15$ nombres.
- Ceux qui sont multiples de $5$ sont les multiples de $10$ : $0, 10, \ldots, 80$, soit $9$ nombres.
- Ceux qui sont multiples de $3$ et de $5$ sont les multiples de $30$ : $0, 30, 60$, soit $3$ nombres.

En additionnant $15 + 9$, on a compté deux fois les $3$ multiples de $30$. Il y a donc $15 + 9 - 3 = 21$ nombres pairs divisibles par $3$ ou par $5$, et

$$45 - 21 = 24 \text{ jours agréables.}$$

**Jours ennuyeux.** Ce sont les numéros impairs de $0$ à $89$ qui ne sont divisibles ni par $3$ ni par $5$. Associons chaque jour $d$ de $0$ à $44$ au jour $d + 45$ : on obtient $45$ paires qui couvrent tous les jours.

- Dans chaque paire, les deux numéros sont de parités différentes, car $45$ est impair.
- Comme $45$ est divisible par $3$ et par $5$, les nombres $d$ et $d + 45$ sont tous les deux divisibles par $3$ ou tous les deux non divisibles, et de même pour $5$.

Chaque jour agréable est donc associé à exactement un jour ennuyeux, et inversement. Il y a autant de jours ennuyeux que de jours agréables.

**Réponse : $24$ jours agréables et $24$ jours ennuyeux.**
