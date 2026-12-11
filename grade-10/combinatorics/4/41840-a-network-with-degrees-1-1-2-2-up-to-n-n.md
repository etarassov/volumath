---
id: "41840"
title: "Un réseau dont les degrés sont 1, 1, 2, 2, ..., n, n"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, degre, recurrence, construction, demonstration]
adapted_from: null
see_also: ["41808"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30781 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 13, «Графы-2», задача 3"
  url: "https://problems.ru/view_problem_details_new.php?id=30781"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30781.html"
---

## Statement

On dessine des points reliés par des traits (au plus un trait entre deux points). Le **degré** d'un point est le nombre de traits qui en partent.

Démontrer que, pour tout entier $n \geqslant 1$, on peut dessiner $2n$ points dont les degrés sont, dans l'ordre croissant, $1, 1, 2, 2, 3, 3, \ldots, n, n$ (chaque valeur de $1$ à $n$ apparaît exactement deux fois).

## Hints

1. Commence par $n = 1$ puis $n = 2$ pour voir comment passer de $n$ à $n + 1$.
2. Raisonne par récurrence : ajoute deux nouveaux points $A$ et $B$ à un réseau qui convient pour $n$.
3. Relie $A$ à un point de chaque degré $1, 2, \ldots, n$ du réseau précédent, et aussi à $B$.

## Solution

On raisonne par récurrence sur $n$.

**Initialisation.** Pour $n = 1$ : deux points reliés par un trait ont chacun le degré $1$.

**Hérédité.** Supposons qu'il existe un réseau $R$ à $2n$ points de degrés $1, 1, 2, 2, \ldots, n, n$. Choisissons dans $R$ **un** point de chaque degré $1, 2, \ldots, n$ (c'est possible, chaque degré apparaît deux fois) : ce sont $n$ points. Ajoutons deux nouveaux points $A$ et $B$, et traçons :

- un trait de $A$ vers chacun des $n$ points choisis ;
- un trait entre $A$ et $B$.

Regardons les degrés dans le nouveau réseau :

- les $n$ points choisis voient leur degré augmenter de $1$ : les degrés $1, 2, \ldots, n$ deviennent $2, 3, \ldots, n+1$ ;
- les $n$ autres points de $R$ gardent leurs degrés $1, 2, \ldots, n$ ;
- $A$ a le degré $n + 1$ et $B$ a le degré $1$.

On trouve ainsi les degrés $1, 2, \ldots, n$ (points non choisis), $2, 3, \ldots, n+1$ (points choisis), $n+1$ (pour $A$) et $1$ (pour $B$) : le degré $1$ apparaît deux fois, chaque degré de $2$ à $n$ apparaît deux fois, et le degré $n + 1$ apparaît deux fois. C'est exactement $1, 1, 2, 2, \ldots, n+1, n+1$.

**Conclusion :** la propriété est vraie pour tout $n \geqslant 1$.
