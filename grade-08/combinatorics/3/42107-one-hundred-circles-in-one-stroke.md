---
id: "42107"
title: "Cent cercles tracés d'un seul trait"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, degre, parite, chemin-eulerien, connexite, cercle]
adapted_from: null
see_also: ["42115", "0234", "42135", "42138"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30808 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 30 ; Иванов С.В., « Математический кружок », глава 5, задача 26"
  url: "https://problems.ru/view_problem_details_new.php?id=30808"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30808.html"
---

## Statement

On dessine dans le plan $100$ cercles, tous différents, de sorte que la figure obtenue soit d'un seul tenant : on peut aller d'un point quelconque de la figure à un autre point en restant sur les cercles.

Montrer qu'on peut tracer toute cette figure sans lever le crayon et sans jamais repasser deux fois sur le même trait.

## Hints

1. Marquez les points où deux cercles se coupent ou se touchent. Combien de traits (arcs de cercle) partent de chacun de ces points ?
2. On admet qu'une figure d'un seul tenant se trace d'un seul trait, en revenant au point de départ, dès que de chaque point partent un nombre pair de traits. Pourquoi est-ce vrai ?

## Solution

Deux cercles différents ont au plus deux points communs. Marquons tous les points communs à au moins deux cercles : ce sont les « carrefours » de la figure. Ils séparent les cercles en arcs, que l'on appelle des **traits**. Si un cercle ne contient qu'un seul carrefour, il forme un trait qui part de ce carrefour et y revient.

**Chaque carrefour a un nombre pair de traits.** Si $k$ cercles passent par un carrefour, chacun donne deux traits qui en partent (un dans chaque sens). Il y a donc $2k$ traits en ce point, un nombre pair.

**Un résultat d'Euler.** On admet le résultat suivant : *si une figure est d'un seul tenant et si de chaque carrefour partent un nombre pair de traits, on peut la tracer d'un seul trait, sans repasser deux fois sur le même trait, et en terminant au point de départ.*

(Voici pourquoi. On part d'un carrefour et on avance sans jamais repasser sur un trait déjà tracé. Quand on arrive à un carrefour autre que le départ, on y est entré par un trait, et comme le nombre de traits est pair, il en reste un pour repartir : on ne peut donc être bloqué qu'au point de départ. On a ainsi tracé une boucle. S'il reste des traits non tracés, comme la figure est d'un seul tenant, l'un d'eux touche la boucle ; on part de là, on fait une nouvelle boucle avec les traits restants, et on l'insère dans la première. On recommence jusqu'à avoir tout tracé.)

La figure des $100$ cercles est d'un seul tenant, et de chaque carrefour partent un nombre pair de traits. **On peut donc la tracer d'un seul trait.**

## Going further

Que peut-on dire si, dans la figure, deux carrefours seulement ont un nombre impair de traits ? (Il faut alors commencer en l'un et finir en l'autre.)
