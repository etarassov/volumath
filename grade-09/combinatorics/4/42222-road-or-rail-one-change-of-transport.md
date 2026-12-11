---
id: "42222"
title: "Route ou rail : un seul changement de moyen de transport"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, recurrence, circuit-hamiltonien, coloriage, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109791 ; олимпиада Название Всероссийская олимпиада по математике год Год 2003 Этап Вариант 5 Класс Класс 9 задача Номер 03.5.9.5 ; олимпиада Название Всероссийская олимпиада по математике год Год 2003 Этап Вариант 5 Класс Класс 10 задача Номер 03.5.10.5"
  url: "https://problems.ru/view_problem_details_new.php?id=109791"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/109791.html"
---
## Statement

Un pays compte $n$ villes. Deux villes quelconques sont reliées soit par une route, soit par une voie ferrée (une seule des deux, mais pas les deux).

Un touriste veut visiter le pays en passant par chaque ville exactement une fois, puis revenir à sa ville de départ.

Montrer qu'il peut choisir sa ville de départ et son itinéraire de sorte qu'il change de moyen de transport **au plus une fois**.

## Hints

1. Dessine les villes comme des points, et colorie en rouge les routes et en bleu les voies ferrées. On cherche un circuit passant par tous les points, fait d'au plus deux morceaux de couleurs différentes.
2. Raisonne par récurrence : si c'est vrai pour $n$ villes, ajoute une ville $M$.
3. Dans le circuit existant, regarde le point où la couleur change, et la couleur de l'arête qui relie $M$ à ce point.

## Solution

Dessinons chaque ville comme un point, une route comme un trait rouge et une voie ferrée comme un trait bleu. Le touriste suit un circuit (un tour fermé) qui passe par toutes les villes. Si, en parcourant ce circuit, les couleurs forment **au plus deux blocs** (un bloc rouge suivi d'un bloc bleu, en tournant autour du circuit), alors le touriste part de la ville où commence un bloc et ne change de moyen de transport qu'une seule fois. Il s'agit donc de montrer, pour $n \ge 3$, qu'il existe un circuit passant une fois par chaque ville dont les couleurs forment au plus deux blocs.

On raisonne par récurrence sur $n$.

**Pour $n = 3$.** Le circuit est le triangle des trois villes, avec trois arêtes ; deux au moins ont la même couleur. Autour du triangle, il y a donc au plus deux blocs.

**Hérédité.** Supposons le résultat vrai pour $n$ villes ($n \ge 3$) et considérons $n + 1$ villes. On enlève une ville $M$. Il existe, par hypothèse, un circuit sur les $n$ autres villes, fait d'au plus deux blocs. On note $A_{n+1} = A_1$ pour alléger l'écriture.

*Cas 1 : toutes les arêtes du circuit $A_1A_2\cdots A_n$ ont la même couleur $c$.* On insère $M$ entre $A_n$ et $A_1$ : le nouveau circuit est $A_1 A_2 \cdots A_n M A_1$. Seules les deux arêtes $A_nM$ et $MA_1$ sont de couleurs inconnues, notons-les $x$ et $y$. Autour du circuit, on lit $c, c, \ldots, c, x, y$.

- Si $x = c$ : on lit $c, \ldots, c, y$, soit au plus deux blocs.
- Si $x \ne c$ et $y = c$ : on lit cycliquement $y, c, \ldots, c, x$, c'est-à-dire $c, \ldots, c$ suivi de $x$ : deux blocs.
- Si $x \ne c$ et $y \ne c$ : on lit $c, \ldots, c, x, y$ avec $x = y$ (la seule autre couleur) : deux blocs.

*Cas 2 : le circuit est fait d'un bloc rouge $A_1A_2\cdots A_m$ et d'un bloc bleu $A_mA_{m+1}\cdots A_nA_1$ (avec $2 \le m \le n$).* Regardons la couleur de l'arête $A_mM$.

- Si $A_mM$ est rouge, on insère $M$ entre $A_m$ et $A_{m+1}$ : le circuit est $A_1\cdots A_m\, M\, A_{m+1}\cdots A_n A_1$. Il commence par des arêtes rouges (jusqu'à $M$), puis l'arête $MA_{m+1}$, de couleur quelconque, puis des arêtes bleues. Que cette arête soit rouge ou bleue, on a au plus deux blocs.
- Si $A_mM$ est bleue, on insère $M$ entre $A_{m-1}$ et $A_m$ : le circuit est $A_1\cdots A_{m-1}\, M\, A_m\cdots A_nA_1$. Il commence par des arêtes rouges, puis l'arête $A_{m-1}M$, de couleur quelconque, puis $MA_m$ qui est bleue, puis des arêtes bleues. Là encore, au plus deux blocs.

**Conclusion.** Pour toute valeur de $n \ge 3$, il existe un circuit passant par toutes les villes, fait d'au plus deux blocs de couleur. Le touriste part de la ville où un bloc commence : il change de moyen de transport au plus une fois. (Pour $n \le 2$ il n'y a rien à montrer.)
