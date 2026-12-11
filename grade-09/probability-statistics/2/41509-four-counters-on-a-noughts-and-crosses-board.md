---
id: "41509"
title: "Quatre pions sur une grille de morpion"
grade: 9
theme: probability-statistics
difficulty: 2
duration_min: 15
tags: [probabilite, denombrement, combinaisons, equiprobabilite, evenement-contraire]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65783 ; Заочная олимпиада по теории вероятностей и статистике, 2016, тур 1, задача 3"
  url: "https://problems.ru/view_problem_details_new.php?id=65783"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65783.html"
---

## Statement

On dispose de quatre pions sur quatre cases choisies au hasard d'une grille $3 \times 3$, comme celle du morpion (toutes les façons de choisir quatre cases sont également probables).

Quelle est la probabilité que trois de ces pions soient alignés, en ligne, en colonne ou en diagonale ?

## Hints

1. Compte le nombre de façons de choisir quatre cases parmi neuf.
2. Combien y a-t-il de lignes de trois cases sur la grille (lignes, colonnes, diagonales) ?
3. Pour une ligne de trois cases donnée, où peut être le quatrième pion ? Peut-on compter deux fois la même disposition ?

## Solution

**Cas possibles.** Choisir $4$ cases parmi $9$ : $\frac{9 \times 8 \times 7 \times 6}{4 \times 3 \times 2 \times 1} = 126$ dispositions, toutes équiprobables.

**Cas favorables.** Sur la grille, il y a $3$ lignes, $3$ colonnes et $2$ diagonales, donc $8$ alignements de trois cases. Pour un alignement donné, le quatrième pion peut être sur n'importe laquelle des $6$ autres cases : $8 \times 6 = 48$ dispositions.

On ne compte pas deux fois la même disposition : si elle contenait deux alignements différents, elle aurait au moins $5$ cases (deux alignements différents ont au plus une case en commun, donc $3 + 3 - 1 = 5$ cases), alors qu'on n'a que $4$ pions.

**Probabilité.** $\frac{48}{126} = \frac{8}{21}$.
