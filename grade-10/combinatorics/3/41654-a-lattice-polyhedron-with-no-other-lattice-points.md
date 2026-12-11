---
id: "41654"
title: "Un polyèdre à sommets entiers, sans autre point entier : au plus 8 sommets"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [principe-des-tiroirs, tiroirs, parite, geometrie-combinatoire, milieu]
adapted_from: null
see_also: ["8028"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79344 ; Московская математическая олимпиада, 40-я, 1977, 9 класс, 2 тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=79344"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/79344.html"
---

## Statement

Dans l'espace, un polyèdre convexe a tous ses sommets en des points à coordonnées entières. Il n'y a **aucun autre point à coordonnées entières** dans le polyèdre : ni à l'intérieur, ni sur les faces, ni sur les arêtes.

Montrer que ce polyèdre a au plus huit sommets.

## Hints

1. Regardez les coordonnées d'un sommet modulo $2$ : combien de « profils de parité » existe-t-il ?
2. Si deux sommets ont le même profil, que dire de leur milieu ?
3. Le milieu de deux sommets d'un polyèdre convexe est-il dans le polyèdre ? Peut-il être lui-même un sommet ?

## Solution

Chaque coordonnée d'un point entier est paire ou impaire. Avec trois coordonnées, il y a $2^3 = 8$ profils de parité possibles : (pair, pair, pair), (pair, pair, impair), etc.

Supposons que le polyèdre ait au moins $9$ sommets. D'après le principe des tiroirs, deux sommets distincts $P$ et $Q$ ont le même profil de parité. Alors chaque coordonnée de $P$ et la coordonnée correspondante de $Q$ ont la même parité, leur somme est paire, et le milieu $M$ de $[PQ]$ a des coordonnées **entières**.

Comme le polyèdre est convexe, $M$ appartient au polyèdre. De plus, $M$ n'est pas un sommet : le milieu de deux sommets d'un polyèdre convexe ne peut pas être un sommet (un sommet n'est le milieu d'aucun segment contenu dans le polyèdre dont il n'est pas une extrémité). Ainsi $M$ est un point entier du polyèdre qui n'est pas un sommet : c'est impossible par hypothèse.

Le polyèdre a donc au plus $8$ sommets. $\square$

(L'exemple du cube $[0,1]^3$, qui a $8$ sommets entiers et aucun autre point entier, montre que $8$ est atteint.)
