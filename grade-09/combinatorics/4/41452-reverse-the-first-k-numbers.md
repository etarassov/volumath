---
id: "41452"
title: "Retourner les k premiers nombres"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [recurrence, algorithme, permutations, invariant]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109512 ; Всероссийская олимпиада по математике, 1993, 5-й этап, 11 класс, задача 6 (автор Д. А. Терешин)"
  url: "https://problems.ru/view_problem_details_new.php?id=109512"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109512.html"
---

## Statement

Les nombres entiers de $1$ à $1993$ sont écrits dans un certain ordre sur une ligne. On effectue l'opération suivante : si le nombre $k$ est écrit en première position, on **retourne** (on écrit à l'envers) les $k$ premiers nombres de la ligne.

Montrer qu'après un certain nombre d'opérations, le nombre $1$ se trouve en première position.

## Hints

1. Essaie avec les nombres de $1$ à $n$ pour un petit $n$, et raisonne par récurrence sur $n$.
2. Regarde la position du plus grand nombre $n$. Que se passe-t-il quand $n$ est en première position ?
3. Si $n$ n'arrive jamais à la dernière place, que peut-on dire du nombre qui s'y trouve ?

## Solution

Démontrons, par récurrence sur $n$, que le résultat vaut pour les nombres de $1$ à $n$ dans n'importe quel ordre.

**Pour $n = 1$,** le nombre $1$ est déjà en première position.

**De $n - 1$ à $n$.** Supposons le résultat vrai pour $n - 1$ nombres. Considérons une ligne de $n$ nombres ($n \geq 2$) ; on regarde le plus grand nombre, $n$.

**Cas 1 : à un moment, $n$ est en dernière position.** Dès lors, $n$ n'en bouge plus : une opération ne touche que les $k$ premières places, où $k$ est le premier nombre, et ce $k$ n'est jamais $n$ (puisque $n$ est à la dernière place et $n \geq 2$), donc $k < n$ et la dernière place n'est pas concernée. Les $n - 1$ premières places évoluent alors comme une ligne des nombres de $1$ à $n - 1$, et l'hypothèse de récurrence donne que $1$ arrive en première position.

**Cas 2 : $n$ n'est jamais en dernière position.** Alors $n$ n'est jamais en première position non plus : si le premier nombre était $n$, on retournerait les $n$ nombres et $n$ irait à la dernière place. Soit $x$ le nombre situé à la dernière place. Comme $n$ n'est jamais en première position, la dernière place n'est jamais touchée, donc $x$ n'y bouge jamais ; en particulier $x$ n'est jamais en première position non plus (car $n \geq 2$, les places première et dernière sont différentes). Ni $n$ ni $x$ n'est donc jamais le premier nombre. Échangeons les valeurs $n$ et $x$ dans la ligne de départ : comme chaque opération ne dépend que de la valeur du premier nombre, qui n'est ni $n$ ni $x$, la suite des opérations est exactement la même et les premiers nombres successifs sont les mêmes dans les deux lignes. Dans la ligne échangée, $n$ est à la dernière place : c'est le cas 1, donc $1$ finit par y être en première position. Comme le premier nombre est le même dans les deux lignes, $1$ finit aussi par être en première position dans la ligne de départ.

Ceci achève la récurrence. **Pour $n = 1993$, le nombre $1$ finit par être en première position.**
