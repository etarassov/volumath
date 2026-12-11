---
id: "41458"
title: "La file d'attente à la banque : les personnes-minutes perdues"
grade: 11
theme: probability-statistics
difficulty: 3
duration_min: 20
tags: [esperance, probabilite, denombrement, minimum, permutations]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65358 ; Заочная олимпиада по теории вероятностей и статистике, 2013, задача 18"
  url: "https://problems.ru/view_problem_details_new.php?id=65358"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65358.html"
---

## Statement

Quand une personne attend une minute dans une file, on dit qu'une « personne-minute » est perdue pour rien. Huit personnes font la queue à la banque : cinq veulent une opération simple, qui dure $1$ minute, et trois veulent une opération longue, qui dure $5$ minutes. Chaque personne attend la fin des opérations de toutes celles qui la précèdent.

a) Quels sont le plus petit et le plus grand nombre total de personnes-minutes perdues ?

b) Quelle est l'espérance de ce nombre, si les clients se placent dans la file dans un ordre aléatoire (tous les ordres sont équiprobables) ?

## Hints

1. La durée de l'opération d'une personne est perdue par chaque personne qui se trouve derrière elle dans la file.
2. a) Compare ce qui se passe quand on échange deux personnes voisines, une opération longue juste devant une opération courte.
3. b) Par symétrie, combien de personnes se trouvent en moyenne derrière une personne donnée ?

## Solution

Chaque opération, de durée $d$, fait attendre toutes les personnes situées derrière celle qui la fait : le nombre total de personnes-minutes perdues est
$$\sum (\text{durée de l'opération}) \times (\text{nombre de personnes derrière}).$$
La personne en $p$-ième position a $8 - p$ personnes derrière elle, soit $7, 6, \ldots, 0$.

**a)** Échangeons deux personnes voisines, en positions $p$ et $p + 1$ : une opération longue ($5$ minutes) juste devant une opération courte ($1$ minute). La contribution des deux passe de $5(8-p) + 1 \cdot (7 - p)$ à $1 \cdot (8-p) + 5(7-p)$, soit une **baisse de $4$**. Donc, dès qu'une opération longue précède une courte, on peut diminuer le total. Le total est minimal quand toutes les opérations courtes passent d'abord, et maximal quand toutes les longues passent d'abord.

- Minimum : courtes en positions $1$ à $5$ ($7, 6, 5, 4, 3$ personnes derrière), longues en positions $6$ à $8$ ($2, 1, 0$) :
$$1 \times (7+6+5+4+3) + 5 \times (2+1+0) = 25 + 15 = 40.$$
- Maximum : longues en positions $1$ à $3$ ($7, 6, 5$), courtes en positions $4$ à $8$ ($4, 3, 2, 1, 0$) :
$$5 \times (7+6+5) + 1 \times (4+3+2+1+0) = 90 + 10 = 100.$$

**b)** Dans un ordre aléatoire, une personne donnée est avec la même probabilité à chacune des $8$ positions, donc le nombre de personnes derrière elle a pour valeur moyenne
$$\frac{7+6+5+4+3+2+1+0}{8} = \text{3,5}.$$
Par linéarité de l'espérance, l'espérance du total est la somme, sur les personnes, de (durée de l'opération) $\times\, \text{3,5}$ :
$$\text{3,5} \times (5 \times 1 + 3 \times 5) = \text{3,5} \times 20 = 70.$$

**Réponses : a) minimum $40$, maximum $100$ ; b) espérance $70$ personnes-minutes.**
