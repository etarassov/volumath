---
id: "41219"
title: "Deux parties disjointes, ou l'une dans l'autre"
grade: 11
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, ensembles, principe-multiplicatif, bijection, reformulation]
adapted_from: null
see_also: ["41217"]
same_as: ["8014"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60399 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 3, задача 2.65"
  url: "https://problems.ru/view_problem_details_new.php?id=60399"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60399.html"
---

## Statement

Soit $C$ un ensemble à $n$ éléments. On choisit deux parties $A$ et $B$ de $C$ (éventuellement
vides ; le couple $(A, B)$ est ordonné). Combien y a-t-il de choix possibles

1. si $A$ et $B$ n'ont aucun élément commun ?
2. si $A$ est contenue dans $B$ ?

## Hints

1. Pour chaque élément $x$ de $C$, il y a peu de situations possibles : $x$ est dans $A$, ou dans $B$, ou… ?
2. Les éléments de $C$ se comportent indépendamment les uns des autres.
3. Pour la question 2, fais la même chose : où peut se trouver un élément par rapport à $A \subset B$ ?

## Solution

**1. $A$ et $B$ disjointes.** Chaque élément $x$ de $C$ se trouve dans exactement une des trois
situations : $x \in A$, $x \in B$, ou $x$ n'est ni dans $A$ ni dans $B$ (il ne peut pas être
dans les deux). Inversement, choisir une situation pour chaque élément détermine $A$ et $B$, et
elles sont bien disjointes. Les $n$ éléments ont chacun $3$ choix, indépendamment :

$$3^n \text{ couples.}$$

Autrement dit, c'est ranger $n$ objets différents dans $3$ tiroirs étiquetés « $A$ », « $B$ » et
« ailleurs ».

**2. $A$ contenue dans $B$.** Cette fois, chaque élément $x$ est dans une des trois situations :
$x \in A$ (et donc $x \in B$), $x \in B$ mais $x \notin A$, ou $x \notin B$. Le même raisonnement
donne encore $3^n$ couples.

On peut aussi passer d'une question à l'autre : le couple $(A, B)$ avec $A \subset B$ correspond
au couple de parties disjointes $(A, B \setminus A)$, et inversement $(A, E)$ disjointes donne
$A \subset A \cup E$.

**Dans les deux cas, il y a $3^n$ choix.**
