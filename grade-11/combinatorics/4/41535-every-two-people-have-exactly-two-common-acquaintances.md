---
id: "41535"
title: "Deux personnes ont toujours exactement deux connaissances communes"
grade: 11
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, double-comptage, denombrement, bijection, construction]
adapted_from: null
see_also: ["41521", "42206"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116699 ; Московская математическая олимпиада, 75-я (2012), 11 класс, задача 4 (автор Сергеев П.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=116699"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/116699.html"
---

## Statement

À une réunion, $n$ personnes sont présentes ($n > 1$). On sait que deux personnes quelconques ont exactement deux connaissances communes parmi les personnes présentes. (« Se connaître » est réciproque, et personne ne se connaît lui-même.)

a) Montrer que chaque personne connaît le même nombre de personnes.

b) Montrer que $n$ peut être plus grand que $4$.

## Hints

1. a) Fixer une personne $A$, qui en connaît $k$. Pour deux connaissances $B$ et $C$ de $A$, il y a exactement deux personnes qui connaissent à la fois $B$ et $C$. L'une est $A$ : on note $D$ l'autre.
2. a) Montrer que $B, C \mapsto D$ associe, à chaque paire de connaissances de $A$, une personne différente de $A$, et que toute personne différente de $A$ est obtenue exactement une fois.
3. b) Penser à une grille $4 \times 4$ dans laquelle on se connaît quand on est dans la même ligne ou la même colonne.

## Solution

**a)** Soit $A$ une personne qui en connaît $k$. Pour chaque paire $\{B, C\}$ de connaissances de $A$, les personnes $B$ et $C$ ont exactement deux connaissances communes : $A$ et une autre personne que l'on note $D(B, C)$.

- *Chaque personne $Z \neq A$ est obtenue.* $Z$ et $A$ ont exactement deux connaissances communes, $B$ et $C$ : ce sont deux connaissances de $A$. Alors $Z$ connaît $B$ et $C$, donc $Z$ est une connaissance commune de $B$ et $C$ différente de $A$ : $Z = D(B, C)$.
- *Elle n'est obtenue qu'une fois.* Si $Z = D(B, C) = D(B', C')$, alors $B, C, B', C'$ sont des connaissances communes de $A$ et $Z$ ; comme il y en a exactement deux, $\{B, C\} = \{B', C'\}$.

L'application $\{B, C\} \mapsto D(B, C)$ est donc une bijection entre les paires de connaissances de $A$ et les $n - 1$ personnes différentes de $A$. Il y a $\frac{k(k-1)}{2}$ paires de connaissances de $A$, donc
$$\frac{k(k-1)}{2} = n - 1.$$
Pour $n$ donné, cette équation $k^2 - k - 2(n-1) = 0$ n'a qu'une seule solution positive $k$. Chaque personne connaît donc le même nombre de personnes (le $k$ qui ne dépend que de $n$).

**b)** Plaçons $16$ personnes dans les cases d'une grille $4 \times 4$ et disons que deux personnes se connaissent si elles sont dans la même ligne ou dans la même colonne.

- Deux personnes d'une même ligne ont pour connaissances communes les deux autres personnes de cette ligne (et personne d'autre, car une personne d'une autre ligne ne peut être dans la colonne des deux).
- Deux personnes de la même colonne : de même, les deux autres personnes de la colonne.
- Deux personnes qui ne sont ni dans la même ligne ni dans la même colonne, en cases $(l_1, c_1)$ et $(l_2, c_2)$ : leurs connaissances communes sont les personnes des cases $(l_1, c_2)$ et $(l_2, c_1)$, et personne d'autre.

La condition est vérifiée avec $n = 16 > 4$.
