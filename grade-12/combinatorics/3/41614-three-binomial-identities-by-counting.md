---
id: "41614"
title: "Trois identités sur les coefficients binomiaux, en comptant"
grade: 12
theme: combinatorics
difficulty: 3
duration_min: 40
tags: [coefficients-binomiaux, double-comptage, identite, triangle-de-pascal, chemins]
adapted_from: null
see_also: ["2403", "1003"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60413, пункты а), г) и д) ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 3, задача 02.079 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11, задача 30. Les pointes б) (règle de Pascal) et в) (somme des carrés) sont déjà dans les fiches 1003 et 2403"
  url: "https://problems.ru/view_problem_details_new.php?id=60413"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60413.html"
---

## Statement

Démontrer les trois égalités suivantes, pour des entiers naturels tels que les deux membres
aient un sens. On cherchera chaque fois une situation que les deux membres comptent, chacun à
sa façon, plutôt qu'un calcul avec des factorielles.

1. Pour $0 \leq k \leq m \leq r$ :
   $$\binom{r}{m} \binom{m}{k} = \binom{r}{k} \binom{r-k}{m-k} .$$
2. Pour $0 \leq k \leq m + n$ (avec la convention $\binom{a}{b} = 0$ quand $b > a$) :
   $$\binom{m}{0}\binom{n}{k} + \binom{m}{1}\binom{n}{k-1} + \cdots + \binom{m}{k}\binom{n}{0} = \binom{m+n}{k} .$$
3. Pour $1 \leq k \leq n$ :
   $$\binom{n-1}{k-1} + \binom{n-2}{k-1} + \cdots + \binom{k-1}{k-1} = \binom{n}{k} .$$

## Hints

1. Pour la première égalité : dans un club de $r$ personnes, on élit un comité de $m$
   personnes, et dans ce comité un bureau de $k$ personnes. Dans quel ordre peut-on faire les
   choix ?
2. Pour la deuxième : une classe compte $m$ filles et $n$ garçons, et on choisit $k$ élèves.
   Classe les choix selon le nombre de filles choisies.
3. Pour la troisième : on choisit $k$ nombres parmi $1, 2, \ldots, n$. Classe les choix selon
   le plus petit nombre choisi.

## Solution

**1. Le comité et son bureau.** Dans un club de $r$ personnes, comptons les façons de choisir
un comité de $m$ personnes et, à l'intérieur du comité, un bureau de $k$ personnes.

- Si l'on choisit d'abord le comité, puis le bureau parmi ses membres : $\binom{r}{m}$ choix
  pour le comité, puis $\binom{m}{k}$ pour le bureau, soit $\binom{r}{m}\binom{m}{k}$.
- Si l'on choisit d'abord le bureau, directement dans le club, puis les $m - k$ autres
  membres du comité parmi les $r - k$ personnes restantes : $\binom{r}{k}\binom{r-k}{m-k}$.

Les deux procédés produisent exactement les mêmes couples (comité, bureau), chacun une fois.
Les deux nombres sont donc égaux.

**2. Les filles et les garçons.** Une classe compte $m$ filles et $n$ garçons ; il y a
$\binom{m+n}{k}$ façons de choisir $k$ élèves.

Classons ces choix selon le nombre $p$ de filles choisies, de $0$ à $k$. Avec $p$ filles, il y
a $\binom{m}{p}$ façons de choisir les filles et $\binom{n}{k-p}$ façons de choisir les
$k - p$ garçons, donc $\binom{m}{p}\binom{n}{k-p}$ choix. Quand $p > m$ ou $k - p > n$, ce
nombre est nul, comme il se doit. En additionnant sur tous les $p$, on obtient le membre de
gauche, qui est donc égal à $\binom{m+n}{k}$.

**3. Le plus petit élément.** Il y a $\binom{n}{k}$ façons de choisir $k$ nombres parmi
$1, 2, \ldots, n$.

Classons ces choix selon le plus petit nombre choisi, noté $j$. Si le plus petit est $j$, les
$k - 1$ autres nombres sont choisis parmi $j + 1, \ldots, n$, qui sont $n - j$ nombres : cela
fait $\binom{n-j}{k-1}$ choix. Le plus petit peut valoir $j = 1, 2, \ldots, n - k + 1$, et les
termes correspondants sont

$$\binom{n-1}{k-1}, \ \binom{n-2}{k-1}, \ \ldots, \ \binom{k-1}{k-1} .$$

Leur somme est donc $\binom{n}{k}$.

## Going further

Dans le triangle de Pascal, la troisième égalité dit qu'en additionnant les nombres d'une
même colonne, du haut jusqu'à une certaine ligne, on obtient le nombre situé juste en dessous à
droite de la dernière case : on l'appelle parfois la « crosse de hockey ». Avec $k = 2$, elle
donne $1 + 2 + \cdots + (n-1) = \binom{n}{2}$.

La deuxième égalité, prise avec $m = n = k$, redonne la somme des carrés d'une ligne du
triangle (fiche 2403).
