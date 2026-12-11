---
id: "42120"
title: "Trois maisons, trois puits"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, graphe-planaire, formule-euler, raisonnement-par-l-absurde, double-comptage]
adapted_from: null
see_also: ["42121", "42126"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30801 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 23 ; Иванов С.В., « Математический кружок », глава 5 « Графы », задача 43"
  url: "https://problems.ru/view_problem_details_new.php?id=30801"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30801.html"
---

## Statement

Peut-on construire trois maisons et creuser trois puits, puis relier chaque maison à chaque puits par un sentier, de façon que deux sentiers ne se croisent jamais ?

On admet la **formule d'Euler** : pour un dessin du plan d'un seul tenant, formé de $S$ points reliés par $A$ lignes qui ne se coupent pas (sauf en leurs extrémités), et qui découpe le plan en $F$ régions, **la région extérieure comprise**,

$$S - A + F = 2 .$$

## Hints

1. Combien de sentiers faut-il, en tout ? Imaginez que c'est possible et dessinez le plan : combien de régions découpe-t-il ?
2. Regardez une région du plan, et faites le tour de son bord. Passe-t-on d'une maison à un puits, puis à une maison ? Combien de sentiers au minimum borde-t-elle ?
3. Comptez de deux façons les côtés de toutes les régions.

## Solution

**Non, c'est impossible.** Supposons que ce soit possible. On a $S = 6$ points (3 maisons, 3 puits) et $A = 9$ sentiers qui ne se coupent pas ; le dessin est d'un seul tenant. D'après la formule d'Euler, $6 - 9 + F = 2$, donc $F = 5$ régions (la région extérieure comprise).

**Chaque région est bordée par au moins quatre sentiers.** Un sentier joint toujours une maison à un puits ; en faisant le tour d'une région, on passe donc alternativement d'une maison à un puits, puis d'un puits à une maison, et ainsi de suite. On revient au point de départ après un nombre **pair** de sentiers. Ce nombre ne peut pas être $2$ : il y aurait alors deux sentiers entre la même maison et le même puits, alors qu'il n'y en a qu'un. Il est donc au moins égal à $4$.

**Comptons les côtés de toutes les régions.** Chaque sentier borde deux régions (une de chaque côté), donc le total des côtés des régions est $2 \times 9 = 18$. Mais $5$ régions bordées chacune par au moins $4$ sentiers donnent au moins $5 \times 4 = 20$ côtés. Or $18 < 20$ : contradiction.

**On ne peut donc pas relier les trois maisons aux trois puits sans croiser deux sentiers.**
