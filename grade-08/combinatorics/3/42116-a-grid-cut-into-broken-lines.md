---
id: "42116"
title: "Un quadrillage découpé en lignes brisées"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, degre, parite, quadrillage, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30807 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 29 (автор Авилов Н.И.)"
  url: "https://problems.ru/view_problem_details_new.php?id=30807"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30807.html"
---

## Statement

On considère le quadrillage de la figure : un carré de $4 \times 4$ cases, de côté de case $1$. Les « lignes brisées » suivent les traits du quadrillage, sans passer deux fois sur le même segment ; la longueur d'une ligne brisée est le nombre de segments de longueur $1$ qu'elle contient.

![Le quadrillage de 4 cases sur 4](42116-figure-1.svg)

Peut-on décomposer le quadrillage (chacun de ses segments faisant partie d'exactement une ligne) en

a) cinq lignes brisées de longueur $8$ ?

b) huit lignes brisées de longueur $5$ ?

## Hints

1. Combien le quadrillage compte-t-il de segments de longueur $1$ ? Cela est-il compatible avec les nombres demandés ?
2. Regardez les points du quadrillage où se rejoignent un nombre **impair** de segments. Combien y en a-t-il ? Chaque ligne brisée a deux bouts.
3. Pour b), cherchez des lignes brisées en forme de « crochet » : un long segment droit et un petit retour.

## Solution

Le quadrillage a $5 \times 5 = 25$ points. Au long du bord, les $4 \times 3 = 12$ points qui ne sont pas des coins ont $3$ segments ; les coins en ont $2$ ; les points intérieurs en ont $4$. Les nombres impairs sont donc aux $12$ points du bord qui ne sont pas des coins. Le quadrillage compte $5 \times 4 + 5 \times 4 = 40$ segments : on a bien $5 \times 8 = 8 \times 5 = 40$.

**a) Non.** Quand une ligne brisée traverse un point (elle y arrive et en repart), elle y utilise deux segments. En un point où se rejoignent $3$ segments, les segments ne peuvent donc pas être utilisés deux par deux : ce point est forcément **le bout** d'au moins une des lignes brisées. Il y a $12$ tels points, donc il faut au moins $12$ bouts. Mais $5$ lignes brisées n'ont que $5 \times 2 = 10$ bouts. C'est impossible.

**b) Oui.** Prenons un repère : le point $(x, y)$ est à $x$ unités à droite et $y$ unités en dessous du coin en haut à gauche, avec $0 \leqslant x, y \leqslant 4$. On forme huit lignes brisées :

- pour chaque $i = 0, 1, 2, 3$, la ligne *verticale* $V_i$ : on descend le long du trait vertical $x = i$ de $(i, 0)$ à $(i, 4)$, puis on tourne à droite d'un segment jusqu'à $(i+1, 4)$ (longueur $4 + 1 = 5$) ;
- pour chaque $j = 0, 1, 2, 3$, la ligne *horizontale* $H_j$ : on avance le long du trait horizontal $y = j$ de $(0, j)$ à $(4, j)$, puis on descend d'un segment jusqu'à $(4, j+1)$ (longueur $4 + 1 = 5$).

![Les huit lignes brisées de longueur 5](42116-figure-2.svg)

Les quatre lignes $V_i$ couvrent les traits verticaux $x = 0, 1, 2, 3$ en entier et les quatre segments du bord du bas. Les quatre lignes $H_j$ couvrent les traits horizontaux $y = 0, 1, 2, 3$ en entier et les quatre segments du bord de droite. Tous les segments sont couverts une fois chacun.

**Réponses : a) non ; b) oui.**
