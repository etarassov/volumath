---
id: "41456"
title: "Des polygones dans un carré : deux se chevauchent forcément"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [principe-des-tiroirs, inclusion-exclusion, double-comptage, aire, geometrie-combinatoire]
adapted_from: null
see_also: ["41457"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 58107 ; Прасолов В.В., «Задачи по планиметрии», МЦНМО, 2001, гл. 21 «Принцип Дирихле», § 3, задача 21.028"
  url: "https://problems.ru/view_problem_details_new.php?id=58107"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/58107.html"
---

## Statement

a) Dans un carré d'aire $6$, on place trois polygones d'aire $3$ chacun. Montrer que deux d'entre eux ont une partie commune d'aire au moins $1$.

b) Dans un carré d'aire $5$, on place neuf polygones d'aire $1$ chacun. Montrer que deux d'entre eux ont une partie commune d'aire au moins $\dfrac{1}{9}$.

## Hints

1. Si les aires ne se chevauchaient pas, que vaudrait l'aire totale occupée ? Compare à l'aire du carré.
2. Découpe le carré en régions où l'ensemble des polygones qui les contiennent est toujours le même. Une région recouverte par $j$ polygones est comptée $j$ fois dans la somme des aires des polygones.
3. Compare $j$ et $\binom{j}{2}$ pour $j = 1, 2, 3, \ldots$ : montre que $j - \binom{j}{2} \leq 1$.

## Solution

Notons $M_1$ la somme des aires des polygones et $M_2$ la somme des aires des intersections de **deux** polygones (pour toutes les paires). Soit $S$ l'aire de leur réunion, qui est au plus l'aire du carré.

**Lemme : $M_1 - M_2 \leq S$.** Découpons le plan en régions telles que, dans chacune, ce sont toujours les mêmes polygones qui la recouvrent. Considérons une région d'aire $a$ recouverte par exactement $j \geq 1$ polygones.

- Elle contribue $j \times a$ à $M_1$ (une fois pour chaque polygone qui la contient) ;
- elle contribue $\binom{j}{2} \times a$ à $M_2$ (une fois pour chaque paire de polygones qui la contiennent) ;
- elle contribue $a$ à $S$.

Or $j - \binom{j}{2} \leq 1$ : on a $1$ pour $j = 1$, $2 - 1 = 1$ pour $j = 2$, $3 - 3 = 0$ pour $j = 3$, et pour $j \geq 3$ ce nombre est négatif ou nul car $\binom{j}{2} = \frac{j(j-1)}{2} \geq j$. En additionnant sur toutes les régions, $M_1 - M_2 \leq S$.

**a)** $M_1 = 3 \times 3 = 9$ et $S \leq 6$, donc $M_2 \geq M_1 - S \geq 3$. Il y a $3$ paires de polygones, dont la somme des aires d'intersection est au moins $3$ : une paire au moins a une intersection d'aire au moins $1$.

**b)** $M_1 = 9$ et $S \leq 5$, donc $M_2 \geq 4$. Il y a $\binom{9}{2} = 36$ paires : l'une d'elles a une intersection d'aire au moins $\dfrac{4}{36} = \dfrac{1}{9}$. $\blacksquare$
