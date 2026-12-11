---
id: "41404"
title: "Combien de diagonales dans un polygone convexe ?"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, diagonales, polygone, double-comptage, reformulation]
adapted_from: null
see_also: ["41403", "41336", "41510", "41532", "41903"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60391 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 3 «Комбинаторика-1», задача 23 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», 2002, гл. 2 «Комбинаторика», § 3"
  url: "https://problems.ru/view_problem_details_new.php?id=60391"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60391.html"
---

## Statement

Une diagonale d'un polygone est un segment qui relie deux sommets non voisins.

Combien de diagonales possède un polygone convexe :

a) à $10$ côtés ?

b) à $k$ côtés, avec $k > 3$ ?

## Hints

1. Choisis un sommet. Vers combien d'autres sommets peut-on tracer une diagonale depuis ce sommet ? Attention à ses deux voisins.
2. En additionnant sur tous les sommets, chaque diagonale est comptée deux fois.

## Solution

**a)** Depuis un sommet du décagone, on peut aller vers $9$ autres sommets, mais les $2$ voisins sont reliés par des côtés, pas par des diagonales. Il part donc $7$ diagonales de chaque sommet.

En additionnant sur les $10$ sommets, on obtient $10 \times 7 = 70$. Chaque diagonale a deux extrémités, elle est donc comptée deux fois. Il y a $70 : 2 = 35$ diagonales.

**b)** De chaque sommet partent $k - 3$ diagonales (tous les sommets sauf lui-même et ses deux voisins). En additionnant on trouve $k(k-3)$, et chaque diagonale est comptée deux fois :
$$\text{nombre de diagonales} = \frac{k(k-3)}{2}.$$

Autre façon de voir : il y a $\frac{k(k-1)}{2}$ segments entre les $k$ sommets, dont $k$ sont des côtés. On retrouve $\frac{k(k-1)}{2} - k = \frac{k(k-3)}{2}$.

**Réponses : a) $35$ diagonales ; b) $\frac{k(k-3)}{2}$ diagonales.**
