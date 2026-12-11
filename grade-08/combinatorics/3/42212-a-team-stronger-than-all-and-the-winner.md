---
id: "42212"
title: "Une équipe plus forte que toutes les autres"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, tournoi, graphe-oriente, maximum, demonstration]
adapted_from: null
see_also: ["8119", "42207"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30826 ; книга Автор Генкин С.А., Итенберг И.В., Фомин Д.В. Год издания 1994 Название Ленинградские математические кружки глава Номер 13 Название Графы-2 задача Номер 048 ; книга Автор Иванов С.В. Название Математический кружок глава Номер 14 Название Разные задачи"
  url: "https://problems.ru/view_problem_details_new.php?id=30826"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30826.html"
---
## Statement

Plusieurs équipes ont joué un tournoi de volley-ball où chaque équipe rencontre une fois chacune des autres. Il n'y a pas de match nul, et une victoire vaut un point.

On dit que l'équipe $A$ est **plus forte** que l'équipe $B$ si, ou bien $A$ a battu $B$, ou bien il existe une équipe $C$ telle que $A$ a battu $C$ et $C$ a battu $B$.

a) Montrer qu'il existe une équipe plus forte que toutes les autres.

b) Montrer que l'équipe qui a gagné le tournoi (celle qui a le plus de points) est plus forte que toutes les autres.

## Hints

1. Pour a), pense à l'équipe qui a gagné le plus de matchs.
2. Prends l'équipe $A$ qui a le plus de victoires, et une équipe $B$ qui ne répond pas à la définition : $A$ n'a pas battu $B$, et aucune équipe battue par $A$ n'a battu $B$. Que sais-tu alors du résultat de $B$ face à $A$ ?
3. Compare le nombre de victoires de $B$ à celui de $A$.

## Solution

On démontre b), et a) en découle puisqu'une équipe qui a gagné le tournoi existe toujours (c'est une équipe qui a le plus grand nombre de victoires).

**Preuve de b).** Soit $A$ une équipe qui a le plus grand nombre de victoires. Supposons, par l'absurde, qu'une équipe $B$ ne soit pas battue par $A$ ni par aucune équipe battue par $A$. Cela signifie :

- $A$ n'a pas battu $B$ ; comme il n'y a pas de match nul, $B$ a battu $A$ ;
- pour chaque équipe $C$ battue par $A$, $C$ n'a pas battu $B$ ; donc $B$ a battu $C$.

Ainsi $B$ a battu toutes les équipes que $A$ a battues, et aussi $A$ elle-même. Les victoires de $B$ comprennent donc toutes celles de $A$ plus une victoire supplémentaire (sur $A$) : $B$ aurait strictement plus de victoires que $A$. C'est impossible, puisque $A$ en a le plus grand nombre.

Donc toute équipe $B$ est battue par $A$, ou bien battue par une équipe que $A$ a battue : $A$ est plus forte que toutes les autres.

**Preuve de a).** L'équipe $A$ ci-dessus (une équipe qui a le plus de victoires) est plus forte que toutes les autres. Elle répond à a).
