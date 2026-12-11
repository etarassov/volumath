---
id: "41508"
title: "Triangles sur les sommets et les milieux d'un décagone"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [denombrement, combinaisons, complementaire, polygone, alignement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116990 ; Московская математическая регата, 2012/13, 10 класс, задача 10.2.3"
  url: "https://problems.ru/view_problem_details_new.php?id=116990"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/116990.html"
---

## Statement

On marque les $10$ sommets d'un décagone régulier et les milieux de ses $10$ côtés, soit $20$ points en tout.

Combien existe-t-il de triangles dont les trois sommets sont des points marqués ?

## Hints

1. Combien y a-t-il de façons de choisir trois points parmi vingt ?
2. Quand trois points ne forment-ils pas un triangle ?
3. Les trois points alignés peuvent-ils être répartis n'importe comment ? Penser à la façon dont une droite coupe le contour d'un polygone convexe.

## Solution

**Tous les triples.** Choisir $3$ points parmi $20$ : $20 \times 19 \times 18 = 6840$ listes, chaque triple étant compté $6$ fois, donc $6840 : 6 = 1140$ triples.

**Les triples alignés.** Trois points forment un triangle sauf s'ils sont alignés. Les $20$ points sont tous sur le contour du décagone, qui est convexe. Une droite qui ne porte pas un côté coupe le contour d'un polygone convexe en au plus deux points. Trois points marqués alignés sont donc forcément sur une même droite portant un côté : les deux sommets et le milieu de ce côté. 

Il y a $10$ côtés, donc exactement $10$ triples alignés.

**Conclusion.** $1140 - 10 = 1130$ triangles.
