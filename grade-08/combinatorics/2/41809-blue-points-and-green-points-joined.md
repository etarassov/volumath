---
id: "41809"
title: "Points bleus et points verts reliés"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [graphe, double-comptage, denombrement]
adapted_from: null
see_also: ["41801"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31077 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 9"
  url: "https://problems.ru/view_problem_details_new.php?id=31077"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31077.html"
---

## Statement

On a dessiné des points, les uns bleus, les autres verts, et relié certains couples de points par des segments. Chaque point bleu est relié à $5$ points bleus et à $10$ points verts. Chaque point vert est relié à $9$ points bleus et à $6$ points verts.

Y a-t-il plus de points bleus ou plus de points verts ?

## Hints

1. Les segments entre deux points de même couleur ne servent à rien : oublie-les.
2. Compte de deux façons les segments qui relient un point bleu à un point vert.

## Solution

Notons $B$ le nombre de points bleus et $V$ le nombre de points verts. Comptons les segments qui relient un point **bleu** à un point **vert**.

- Chaque point bleu en porte $10$ : on en trouve $10\,B$.
- Chaque point vert en porte $9$ : on en trouve $9\,V$.

C'est le même nombre de segments, donc
$$10\,B = 9\,V, \qquad \text{d'où} \qquad V = \frac{10}{9}\,B > B.$$

**Conclusion :** il y a plus de points verts que de points bleus.
