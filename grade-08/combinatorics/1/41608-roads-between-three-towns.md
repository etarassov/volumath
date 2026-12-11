---
id: "41608"
title: "Les routes entre trois villes"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, principe-multiplicatif, principe-additif]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60335 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 1 «Сложить или умножить?», задача 02.001 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 3, задачи 3, 4"
  url: "https://problems.ru/view_problem_details_new.php?id=60335"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60335.html"
---

## Statement

Au pays des Merveilles, il y a trois villes $A$, $B$ et $C$. Six routes vont de $A$ à $B$, et
quatre routes vont de $B$ à $C$.

1. De combien de façons peut-on aller de $A$ à $C$ ?
2. On construit une nouvelle ville $D$, avec deux routes de $A$ à $D$ et deux routes de $D$ à
   $C$. De combien de façons peut-on maintenant aller de $A$ à $C$ (sans repasser deux fois par
   la même ville) ?

## Hints

1. Choisis d'abord la route de $A$ à $B$. Pour chacun de ces choix, combien de façons de
   continuer jusqu'à $C$ ?
2. Pour la deuxième question, un trajet passe soit par $B$, soit par $D$. Compte chaque sorte
   séparément.

## Solution

**1.** On choisit une des $6$ routes de $A$ à $B$, puis, quelle que soit celle-ci, une des $4$
routes de $B$ à $C$. Chaque route de $A$ à $B$ se prolonge de $4$ façons, d'où

$$6 \times 4 = 24 \text{ trajets.}$$

**2.** Un trajet de $A$ à $C$ passe maintenant soit par $B$, soit par $D$, jamais par les deux.

- Par $B$ : les $24$ trajets de la question 1.
- Par $D$ : $2 \times 2 = 4$ trajets.

Les deux sortes de trajets sont différentes, on les additionne : $24 + 4 = 28$.

**Réponses : $24$ trajets, puis $28$ trajets.**

## Going further

On multiplie quand on fait un choix **puis** un autre ; on additionne quand on fait un choix
**ou** un autre. Que deviendrait la réponse s'il existait aussi une route directe de $B$ à $D$,
que l'on peut emprunter dans les deux sens ?
