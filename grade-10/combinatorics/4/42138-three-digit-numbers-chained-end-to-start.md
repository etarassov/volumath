---
id: "42138"
title: "Les nombres de trois chiffres bout à bout"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [graphe-oriente, chemin-eulerien, degre, chiffres, reformulation]
adapted_from: null
see_also: ["42129", "42107"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78171 ; Московская математическая олимпиада, 22-я, 1959, 7 класс, 1 тур, задача 3"
  url: "https://problems.ru/view_problem_details_new.php?id=78171"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/78171.html"
---

## Statement

Peut-on ranger tous les nombres de trois chiffres qui ne se terminent pas par $0$ en une suite, chacun apparaissant une seule fois, de façon que **le dernier chiffre de chaque nombre soit égal au premier chiffre du nombre suivant** ?

(Par exemple, $123$ peut être suivi de $345$ ou de $390$.)

## Hints

1. Combien y a-t-il de tels nombres ? Pour chacun, quels chiffres comptent : le premier, le dernier, le chiffre du milieu ?
2. Dessinez neuf points, un par chiffre de $1$ à $9$. Que représente un nombre comme $\overline{abc}$ sur ce dessin ?
3. On admet que si, en chaque point d'un dessin d'un seul tenant, il y a autant de flèches qui arrivent que de flèches qui partent, on peut parcourir toutes les flèches une et une seule fois en les suivant. Utilisez-le.

## Solution

**Le dessin.** Traçons neuf points, numérotés $1, 2, \ldots, 9$. À chaque nombre $\overline{abc}$ de trois chiffres ($a$ de $1$ à $9$, $b$ de $0$ à $9$, $c$ de $1$ à $9$), on associe une **flèche** qui va du point $a$ au point $c$ et qui porte l'étiquette $b$. Une flèche peut aller d'un point à lui-même quand $a = c$.

Il y a $9 \times 10 \times 9 = 810$ flèches, une par nombre.

**Autant de flèches qui arrivent que de flèches qui partent.** Prenons un point $v$. Les flèches qui en partent correspondent aux nombres qui commencent par $v$ : $b$ prend $10$ valeurs et $c$ en prend $9$, donc $90$ flèches. Celles qui y arrivent correspondent aux nombres qui finissent par $v$ : $a$ prend $9$ valeurs et $b$ en prend $10$, donc $90$ flèches. Le dessin est d'un seul tenant (il y a même des flèches de chaque point vers chaque autre point).

**Conclusion.** Admettons le résultat d'Euler : *si un dessin de flèches d'un seul tenant est tel qu'en chaque point arrivent autant de flèches qu'il n'en part, on peut le parcourir en suivant chaque flèche exactement une fois.* (Pour s'en convaincre : on avance en suivant des flèches non encore utilisées ; on ne peut être bloqué qu'au point de départ, puisqu'ailleurs, si l'on est entré par une flèche, il en reste une pour repartir ; cela donne une boucle ; s'il reste des flèches, comme le dessin est d'un seul tenant, une d'elles touche la boucle, on y fait une nouvelle boucle qu'on insère dans la première, et ainsi de suite.)

On obtient ainsi une suite de $810$ flèches $f_1, f_2, \ldots, f_{810}$ dans laquelle chaque flèche part du point où la précédente arrive. Les nombres correspondants, dans cet ordre, forment une suite où chaque nombre apparaît une fois, et le dernier chiffre de chaque nombre est le premier chiffre du suivant.

**Oui, c'est possible.**
