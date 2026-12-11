---
id: "41911"
title: "Cent routes par ville, et une route fermée"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, degre, connexite, lemme-des-poignees-de-main, parite, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["41910", "41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30430 ; книга Генкин С.А., Итенберг И.В., Фомин Д.В. «Ленинградские математические кружки» (1994), гл. 6 «Графы-1», задача 17 ; книга Иванов С.В. «Математический кружок»"
  url: "https://problems.ru/view_problem_details_new.php?id=30430"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30430.html"
---

## Statement

Dans un pays, de chaque ville partent exactement $100$ routes, et l'on peut aller de n'importe quelle ville à n'importe quelle autre. On ferme une route pour travaux.

Montrer que l'on peut encore aller de n'importe quelle ville à n'importe quelle autre.

## Hints

1. Si la route fermée relie $A$ et $B$, il suffit de montrer qu'on peut encore aller de $A$ à $B$. Pourquoi ?
2. Suppose qu'on ne puisse plus aller de $A$ à $B$. Considère l'ensemble des villes atteignables depuis $A$.
3. Additionne les nombres de routes qui partent des villes de cet ensemble.

## Solution

Soit $AB$ la route fermée. Il suffit de montrer qu'on peut encore aller de $A$ à $B$ : tout trajet qui empruntait la route $AB$ pourra alors la contourner.

Supposons qu'on ne puisse plus aller de $A$ à $B$. Notons $G$ le groupe formé de $A$ et de toutes les villes atteignables depuis $A$ avec les routes restantes ; $B$ n'en fait pas partie.

Toute route restante qui part d'une ville de $G$ aboutit dans $G$. Additionnons le nombre de routes restantes qui partent de chacune des villes de $G$. Chaque route est comptée deux fois, la somme est donc **paire**.

Calculons-la autrement : $A$ a perdu une route, il lui en reste $99$ ; les autres villes de $G$ (qui ne sont pas $B$) en ont gardé $100$ chacune. Si $G$ compte $k$ villes, la somme vaut
$$99 + 100(k - 1),$$
qui est **impaire**. C'est une contradiction.

**Conclusion.** On peut encore aller de $A$ à $B$, donc de n'importe quelle ville à n'importe quelle autre.

## Going further

Que devient la preuve si, de chaque ville, partent exactement $101$ routes au lieu de $100$ ? Où le raisonnement cesse-t-il de fonctionner ?
