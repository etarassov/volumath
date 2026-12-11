---
id: "42225"
title: "Deux pays, des vols à sens unique et un circuit de quatre villes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, graphe-oriente, graphe-biparti, raisonnement-par-l-absurde, ensembles]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79589 ; олимпиада Название Московская математическая олимпиада год Номер 54 Год 1991 вариант Класс 8 задача Номер 5"
  url: "https://problems.ru/view_problem_details_new.php?id=79589"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/79589.html"
---
## Statement

Deux pays sont reliés par un réseau aérien : deux villes quelconques situées dans des pays différents sont reliées par exactement un vol, et dans un seul sens. Il n'y a aucun vol entre deux villes du même pays. De plus, de chaque ville, on peut s'envoler vers au moins une autre ville.

Montrer qu'il existe quatre villes $A$, $B$, $C$, $D$ telles qu'on puisse voler directement de $A$ vers $B$, de $B$ vers $C$, de $C$ vers $D$ et de $D$ vers $A$.

## Hints

1. Pour chaque ville $A$ du premier pays, note $M(A)$ l'ensemble des villes du second pays vers lesquelles on peut voler depuis $A$. Que peut-on dire des villes du second pays qui ne sont pas dans $M(A)$ ?
2. Suppose que, pour tous les $A$ et $C$ du premier pays, l'un des deux ensembles $M(A)$, $M(C)$ soit toujours contenu dans l'autre. Prends le plus petit des ensembles $M$. Que se passe-t-il pour une ville de cet ensemble ?
3. Il y a donc deux ensembles $M(A)$ et $M(C)$, chacun ayant un élément absent de l'autre. Appelle $B$ un élément de $M(A)$ qui n'est pas dans $M(C)$, et $D$ un élément de $M(C)$ qui n'est pas dans $M(A)$.

## Solution

Appelons $X$ le premier pays et $Y$ le second. Pour chaque ville $A$ de $X$, notons $M(A)$ l'ensemble des villes de $Y$ vers lesquelles on peut voler depuis $A$. Pour une ville de $Y$ qui n'est **pas** dans $M(A)$, le vol qui la relie à $A$ va dans l'autre sens : de cette ville vers $A$. De plus, chaque ensemble $M(A)$ est non vide, car de $A$ on peut s'envoler quelque part et les vols de $A$ ne vont que vers $Y$.

**Deux ensembles qui ne sont pas emboîtés.** Supposons, par l'absurde, que pour deux villes quelconques $A$ et $C$ de $X$, l'un des ensembles $M(A)$ et $M(C)$ soit contenu dans l'autre. Alors, parmi les ensembles $M(A)$, celui qui compte le moins de villes est contenu dans tous les autres. Choisissons une ville $B$ de cet ensemble. Alors $B$ est dans $M(A)$ pour **toute** ville $A$ de $X$ : il y a un vol de chaque ville de $X$ vers $B$, donc aucun vol ne part de $B$ (les seuls vols de $B$ iraient vers $X$). Cela contredit le fait qu'on peut s'envoler de chaque ville.

Il existe donc deux villes $A$ et $C$ de $X$ telles que $M(A)$ n'est pas contenu dans $M(C)$ et $M(C)$ n'est pas contenu dans $M(A)$. Choisissons une ville $B$ dans $M(A)$ mais pas dans $M(C)$, et une ville $D$ dans $M(C)$ mais pas dans $M(A)$.

**Le circuit.**

- $B \in M(A)$ : on vole de $A$ vers $B$.
- $B \notin M(C)$ : on vole de $B$ vers $C$.
- $D \in M(C)$ : on vole de $C$ vers $D$.
- $D \notin M(A)$ : on vole de $D$ vers $A$.

Les quatre villes $A, B, C, D$ vérifient donc $A \to B \to C \to D \to A$.
