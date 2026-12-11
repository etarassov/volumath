---
id: "41646"
title: "Payer l'auberge avec les anneaux d'une chaîne d'or"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, minimum, construction, sous-ensembles, tiroirs]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60320, пункт а) ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 1, § 3, задача 01.047. Le point б) (le plus grand nombre d'anneaux avec n coupures, (n+1)·2^n − 1) n'est pas repris ici"
  url: "https://problems.ru/view_problem_details_new.php?id=60320"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60320.html"
---

## Statement

Un voyageur s'arrête à l'auberge. L'aubergiste accepte d'être payé avec les anneaux d'une chaîne d'or que le voyageur porte au poignet, à condition d'être payé chaque jour : chaque jour, l'aubergiste doit détenir **un anneau de plus que la veille**. (Il peut rendre de la monnaie : par exemple rendre deux anneaux et en recevoir trois.)

La chaîne est fermée en cercle et compte $11$ anneaux. Le voyageur compte rester exactement $11$ jours à l'auberge. Pour payer, il peut ouvrir (« scier ») certains anneaux : un anneau scié devient un anneau libre, et la chaîne se sépare en morceaux.

Quel est le plus petit nombre d'anneaux que le voyageur doit scier ?

## Hints

1. Combien de morceaux obtient-on en sciant $1$ anneau d'une chaîne fermée ? Et en sciant $2$ ?
2. Le jour $k$, l'aubergiste doit détenir $k$ anneaux, avec des morceaux entiers du voyageur. Combien de sommes différentes peut-on faire avec $m$ morceaux ?
3. Pour $2$ anneaux sciés, essayez de séparer des morceaux de $3$ et de $6$ anneaux.

## Solution

**Une coupure ne suffit pas.** En sciant un seul anneau, on obtient un anneau libre et un morceau de $10$ anneaux : deux morceaux seulement. Avec deux morceaux, on peut former $3$ nombres d'anneaux au plus (un seul des deux, l'autre, ou les deux), alors qu'il faut pouvoir en former $11$ différents. Zéro coupure est encore pire.

**Deux coupures suffisent.** En sciant deux anneaux bien choisis, on obtient deux anneaux libres et deux morceaux de $3$ et de $6$ anneaux (on a bien $1 + 1 + 3 + 6 = 11$). Voici comment payer, l'aubergiste détenant :

| jour | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ce qu'il détient | $1$ | $1+1$ | $3$ | $3+1$ | $3+1+1$ | $6$ | $6+1$ | $6+1+1$ | $6+3$ | $6+3+1$ | $6+3+1+1$ |

Le passage d'un jour à l'autre se fait en rendant des morceaux et en en donnant d'autres : par exemple le jour $3$ le voyageur reprend les deux anneaux libres et donne le morceau de $3$ ; le jour $6$, il reprend le morceau de $3$ et les deux anneaux, et donne le morceau de $6$.

**Le voyageur doit scier $2$ anneaux.**
