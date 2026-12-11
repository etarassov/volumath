---
id: "41232"
title: "Tous les escaliers qui tiennent dans un rectangle"
grade: 12
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [partition, bijection, chemins, coefficients-binomiaux, reformulation]
adapted_from: null
see_also: ["41230", "41231"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61528 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 11, § 4, задача 11.101"
  url: "https://problems.ru/view_problem_details_new.php?id=61528"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61528.html"
---

## Statement

Pour des entiers $k, l \geq 0$ et $n$, on note $P_{k,l}(n)$ le nombre d'écritures de $n$ comme
somme d'**au plus $k$ termes**, tous des entiers compris entre $1$ et $l$, sans tenir compte de
l'ordre. Par convention, $P_{k,l}(0) = 1$ (l'écriture vide) et $P_{k,l}(n) = 0$ si $n < 0$.

Par exemple $P_{2,3}(4) = 2$, car $4 = 3 + 1 = 2 + 2$ (l'écriture $4$ a un terme trop grand et
$2 + 1 + 1$ a trop de termes).

On représente une écriture $n = a_1 + a_2 + \cdots + a_m$, avec $a_1 \geq a_2 \geq \cdots \geq a_m$,
par un escalier de cases : une rangée de $a_1$ cases, en dessous une rangée de $a_2$ cases, etc.,
toutes alignées à gauche. Les écritures comptées par $P_{k,l}(n)$ sont celles dont l'escalier tient
dans un rectangle de $k$ rangées et $l$ colonnes.

Démontrer que

$$P_{k,l}(0) + P_{k,l}(1) + P_{k,l}(2) + \cdots + P_{k,l}(kl) = \binom{k+l}{k} .$$

## Hints

1. La somme compte tous les escaliers (y compris l'escalier vide) qui tiennent dans le rectangle de $k$ rangées et $l$ colonnes, calés dans le coin en haut à gauche.
2. Suis le bord de l'escalier, du coin en bas à gauche du rectangle jusqu'au coin en haut à droite. Quels pas fait-on ?

## Solution

**Ce que compte la somme.** La somme compte toutes les écritures de tous les entiers de $0$ à $kl$
en au plus $k$ termes compris entre $1$ et $l$, c'est-à-dire tous les escaliers, vide compris, qui
tiennent dans un rectangle de $k$ rangées et $l$ colonnes, calés dans le coin en haut à gauche.

**Les escaliers sont des chemins.** Suivons la frontière entre les cases de l'escalier et les autres
cases du rectangle, en partant du coin en bas à gauche du rectangle et en arrivant au coin en haut à
droite. Comme les rangées de l'escalier raccourcissent en descendant, cette frontière n'avance que
par des pas d'une case **vers le haut** ou **vers la droite**. Elle fait en tout $k$ pas vers le
haut et $l$ pas vers la droite.

Inversement, tout chemin de ce type, formé de $k$ pas vers le haut et $l$ pas vers la droite,
découpe le rectangle en deux morceaux, et le morceau en haut à gauche est un escalier qui tient dans
le rectangle. Les deux constructions se défont l'une l'autre.

**Le comptage.** Un tel chemin est une suite de $k + l$ pas, dont il suffit de choisir lesquels
sont les $k$ pas vers le haut : il y a $\binom{k+l}{k}$ chemins.

**La somme vaut donc $\binom{k+l}{k}$.**

*Autre correspondance.* On peut aussi associer à l'escalier $a_1 \geq a_2 \geq \cdots \geq a_k \geq 0$
(complété par des zéros) l'ensemble $\{a_k + 1, a_{k-1} + 2, \ldots, a_1 + k\}$ : ce sont $k$ entiers
distincts de $\{1, 2, \ldots, k + l\}$, et chaque partie à $k$ éléments est obtenue une seule fois.
