---
id: "41338"
title: "Somme des carrés des produits sans voisins"
grade: 12
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [recurrence, sous-ensembles, somme, factorielle]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98036 ; Турнир городов, 11-й турнир (1989/1990), осенний тур, основной вариант, 10–11 классы, задача 2 (фольклор)"
  url: "https://problems.ru/view_problem_details_new.php?id=98036"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98036.html"
---

## Statement

On considère tous les sous-ensembles **non vides** de $\{1, 2, 3, \ldots, n\}$ qui ne contiennent
**jamais deux entiers consécutifs**. Pour chacun, on calcule le produit de ses éléments, que l'on élève
au carré. Démontrer que la somme de tous ces carrés est égale à $(n+1)! - 1$.

## Hints

1. Calcule la somme pour $n = 1$, $2$, $3$ et vérifie la formule.
2. Appelle $S_n$ la somme. Sépare les sous-ensembles selon qu'ils contiennent $n$ ou non.
3. S'ils contiennent $n$, que dire de $n - 1$ ? Raisonne par récurrence, en posant $S_0 = 0$.

## Solution

Notons $S_n$ la somme cherchée, avec $S_0 = 0$ (aucun sous-ensemble non vide dans l'ensemble vide $\varnothing$).

**Petits cas.** Pour $n = 1$, il n'y a que $\{1\}$ : $S_1 = 1 = 2! - 1$. Pour $n = 2$, il y a $\{1\}$ et
$\{2\}$ (le sous-ensemble $\{1,2\}$ est interdit) : $S_2 = 1 + 4 = 5 = 3! - 1$.

**Une relation.** Pour $n \ge 2$, séparons les sous-ensembles admissibles de $\{1, \ldots, n\}$ en trois groupes :

- le sous-ensemble $\{n\}$ seul, qui contribue $n^2$ ;
- ceux qui contiennent $n$ et un autre élément : ils ne contiennent pas $n - 1$, donc le reste est un
  sous-ensemble admissible non vide de $\{1, \ldots, n-2\}$ ; leur produit est $n$ fois celui de ce reste,
  d'où un total de $n^2 S_{n-2}$ ;
- ceux qui ne contiennent pas $n$ : ce sont les sous-ensembles admissibles de $\{1, \ldots, n-1\}$, de somme $S_{n-1}$.

Donc
$$S_n = n^2 + n^2 S_{n-2} + S_{n-1}.$$

**Récurrence.** Supposons $S_{n-1} = n! - 1$ et $S_{n-2} = (n-1)! - 1$ (vrai pour $n = 2$ avec les valeurs
de départ, car $S_0 = 0 = 1! - 1$). Alors
$$S_n = n^2 + n^2\bigl((n-1)! - 1\bigr) + n! - 1 = n^2\,(n-1)! + n! - 1 = n \cdot n! + n! - 1 = (n+1)\,n! - 1 = (n+1)! - 1.$$

**Conclusion.** Pour tout $n \ge 1$, $S_n = (n+1)! - 1$.
