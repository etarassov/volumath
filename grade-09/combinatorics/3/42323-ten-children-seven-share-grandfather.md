---
id: "42323"
title: "Dix enfants, et sept petits-enfants d'un même grand-père"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, principe-des-tiroirs, double-comptage, disjonction-de-cas]
adapted_from: null
see_also: ["7321"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 115467 ; Окружная олимпиада (Москва), 2009, 8 класс, задача 06.4.8.6"
  url: "https://problems.ru/view_problem_details_new.php?id=115467"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/115467.html"
---

## Statement

À l'anniversaire de Vasya, il y avait $10$ enfants (Vasya compris). Chaque enfant a exactement **deux** grands-pères. On constate que deux enfants quelconques ont toujours **un grand-père commun**.

Montrer que sept de ces enfants ont un même grand-père.

## Hints

1. Si un grand-père est commun à tous les enfants, c'est fini. Sinon, regardez un enfant $X$ avec ses grands-pères $a$ et $b$, puis un enfant $Y$ qui n'a pas $a$ comme grand-père.
2. Montrez qu'il n'y a en fait que trois grands-pères en jeu, et que chaque enfant en a deux parmi ces trois.
3. Combien de « places de grand-père » y a-t-il en tout ? Comparez avec $3 \times 6$.

## Solution

Si un grand-père est commun à tous les enfants, il a $10 \geq 7$ petits-enfants : c'est fini. Supposons donc qu'aucun grand-père n'est commun aux dix enfants.

Prenons un enfant $X$, dont les grands-pères sont $a$ et $b$. Comme $a$ n'est pas commun à tous, il existe un enfant $Y$ qui n'a pas $a$ pour grand-père ; $Y$ a un grand-père commun avec $X$, donc c'est $b$ : les grands-pères de $Y$ sont $b$ et un autre $c \neq a$. Comme $b$ n'est pas commun à tous, il existe un enfant $Z$ qui n'a pas $b$ ; il a un grand-père commun avec $X$ (donc $a$) et un avec $Y$ (donc $c$) : ses grands-pères sont $a$ et $c$.

Tout autre enfant $W$ a un grand-père commun avec chacun de $\{a, b\}$, $\{b, c\}$ et $\{a, c\}$. S'il n'avait qu'un seul grand-père dans $\{a, b, c\}$, par exemple $a$, il n'aurait rien en commun avec $\{b, c\}$. Il a donc deux grands-pères parmi $a, b, c$ (et comme il en a exactement deux, ce sont tous les siens).

Ainsi chaque enfant a pour grands-pères deux des trois $a, b, c$. Les $10$ enfants représentent $20$ « places de grand-père » réparties sur $a, b, c$. Si chacun des trois avait au plus $6$ petits-enfants, on aurait au plus $18 < 20$ places : c'est impossible. L'un des trois grands-pères a donc au moins $7$ petits-enfants parmi les dix. $\blacksquare$
