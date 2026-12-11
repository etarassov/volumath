---
id: "42030"
title: "Une figure de 2n cases d'un seul tenant se découpe en n rectangles"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 45
tags: [perimetre, parite, pavage, quadrillage, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98465 ; Турнир городов, 21-й (1999/2000), осенний тур, основной вариант, 10-11 класс, задача 6 (Шаповалов А.В., Шаповалов М.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98465"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98465.html"
---

## Statement

Sur une grande feuille quadrillée, on a marqué $2n$ cases de façon qu'une tour (de jeu d'échecs) puisse aller de n'importe quelle case marquée à n'importe quelle autre en passant uniquement par des cases marquées, d'une case à une case voisine (par un côté) : la figure est « d'un seul tenant ».

Montrer que la figure formée par les cases marquées peut être découpée, le long des lignes du quadrillage, en exactement $n$ rectangles.

## Hints

1. Le périmètre d'une figure est le nombre de côtés de cases sur son bord. Comment varie-t-il quand on colle une case à une figure ?
2. Montrez que le périmètre d'une figure d'un seul tenant de $2n$ cases est au plus $4n + 2$.
3. Séparez le périmètre en deux parties : les côtés horizontaux et les côtés verticaux. Chacune est paire, donc l'une d'elles est au plus $2n$.
4. Découpez la figure en colonnes (ou en lignes) de cases.

## Solution

**Périmètre.** Construisons la figure en partant d'une case et en collant les autres une à une, chacune par au moins un de ses côtés à une case déjà posée (c'est possible puisque la figure est d'un seul tenant). Une case seule a pour périmètre $4$. Quand on colle une case par $s \ge 1$ côtés, le périmètre augmente de $4 - 2s$ : de $+2$ si $s = 1$, de $0$ ou moins si $s \ge 2$. On colle $2n - 1$ cases, donc le périmètre de la figure est au plus
$$4 + 2(2n - 1) = 4n + 2 .$$

**Parité.** Notons $P_h$ le nombre de côtés **horizontaux** du bord de la figure et $P_v$ celui des côtés **verticaux**. Dans chaque colonne, en descendant, on passe de « case non marquée » à « case marquée » puis revient, un nombre pair de fois : $P_h$ est pair. De même $P_v$ est pair. Comme $P_h + P_v \le 4n + 2$, les deux ne peuvent pas être tous deux supérieurs ou égaux à $2n + 2$ : l'un des deux est au plus $2n$. Quitte à tourner la figure d'un quart de tour, supposons $P_h \le 2n$.

**Découpe.** Découpons la figure le long des lignes verticales du quadrillage, en « colonnes » : dans chaque colonne, les cases marquées forment des segments verticaux d'un seul tenant (ce sont des rectangles de largeur $1$). Chacun de ces segments a un côté horizontal en haut et un en bas sur le bord de la figure : il utilise donc deux côtés horizontaux de $P_h$. Il y a donc au plus $\dfrac{P_h}{2} \le n$ segments, c'est-à-dire au plus $n$ rectangles.

**Exactement $n$ rectangles.** Si l'on a moins de $n$ rectangles, on en coupe un en deux (un rectangle de plus d'une case peut toujours être coupé), et ainsi de suite, jusqu'à en avoir exactement $n$. C'est possible : on a $2n \ge n$ cases au total, donc on peut aller jusqu'à $2n$ rectangles d'une case.

**Conclusion.** La figure se découpe en exactement $n$ rectangles.
