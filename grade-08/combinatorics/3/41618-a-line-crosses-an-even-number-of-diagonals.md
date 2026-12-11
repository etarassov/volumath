---
id: "41618"
title: "Une droite coupe un nombre pair de diagonales"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, principe-multiplicatif, parite, diagonales, polygone]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64509 ; Турнир городов, XXX турнир (2008/2009), весенний тур, базовый вариант, 8-9 класс, задача 1 (автор Гальперин Г.А.)"
  url: "https://problems.ru/view_problem_details_new.php?id=64509"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/64509.html"
---

## Statement

Dans un polygone convexe à $2009$ sommets, on trace toutes les diagonales. Une droite coupe le
polygone mais ne passe par aucun de ses sommets.

Montrer que cette droite coupe un nombre pair de diagonales.

## Hints

1. La droite partage les sommets en deux groupes, de part et d'autre. Une diagonale est coupée
   par la droite exactement quand…
2. Si un côté contient $m$ sommets et l'autre $n$, combien de segments joignant deux sommets
   sont coupés par la droite ?
3. Parmi ces segments, combien sont des côtés du polygone, et non des diagonales ?

## Solution

La droite ne passe par aucun sommet : elle laisse $m$ sommets d'un côté et $n$ de l'autre, avec
$m + n = 2009$, et $m \geq 1$, $n \geq 1$ puisqu'elle coupe le polygone.

Un segment qui joint deux sommets est coupé par la droite exactement quand ses deux extrémités
sont de part et d'autre de la droite. On choisit une extrémité parmi les $m$ sommets d'un côté
et l'autre parmi les $n$ de l'autre : il y a $m \times n$ tels segments.

Parmi eux, combien sont des côtés du polygone ? Le contour du polygone est une ligne fermée ; la
droite le traverse en entrant et en sortant, exactement deux fois puisque le polygone est
convexe. Donc **exactement deux côtés** sont coupés, et la droite coupe $mn - 2$ diagonales.

Enfin $m + n = 2009$ est impair, donc l'un des deux nombres $m$, $n$ est pair, et le produit
$mn$ est pair. Alors $mn - 2$ est pair.

**La droite coupe un nombre pair de diagonales.**

## Going further

Que se passe-t-il pour un polygone convexe à $2010$ sommets ? Trouver une droite qui coupe un
nombre impair de diagonales.
