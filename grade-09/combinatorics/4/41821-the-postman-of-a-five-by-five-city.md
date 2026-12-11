---
id: "41821"
title: "Le facteur d'une ville en damier 5 × 5"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, degre, chemin-eulerien, minimum, minoration, construction, parite, quadrillage]
adapted_from: null
see_also: ["41822", "41843", "41914"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60632 ; Алфутова Н.Б., Устинов А.В., Алгебра и теория чисел (МЦНМО, 2002), гл. 4 «Арифметика остатков», §1 «Чётность», задача 04.006"
  url: "https://problems.ru/view_problem_details_new.php?id=60632"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/60632.html"
---

## Statement

Une ville a la forme d'un carré divisé en $5 \times 5$ blocs : ses rues sont les segments de la figure ci-dessous, chaque petit côté mesurant $1$ km (il y a donc $12$ rues de $5$ km, soit $60$ km de rues en tout).

![Le réseau des rues : six rues horizontales et six rues verticales de 5 km, qui se croisent en 36 carrefours](41821-figure-1.svg)

Un facteur doit passer par **chaque** rue de la ville au moins une fois, puis revenir à son point de départ. Il peut passer plusieurs fois par la même rue.

Quelle est la plus petite longueur possible de son parcours ?

## Hints

1. Combien de kilomètres de rues y a-t-il ? Le facteur doit en parcourir au moins autant.
2. Regarde les carrefours situés sur le bord de la ville, qui ne sont pas des coins : combien de rues y aboutissent ? Dans un parcours fermé, combien de fois le facteur entre-t-il en un carrefour, par rapport au nombre de fois où il en sort ?
3. Au carrefour de bord, le facteur utilise un nombre **pair** de passages sur les trois rues qui y aboutissent. Que doit-il faire sur l'une d'elles ?
4. Pour la construction, double certaines rues du bord, de sorte que tous les carrefours aient un nombre pair de rues, et utilise le théorème d'Euler.

## Solution

**Minoration.** Il y a $4 \times 4 = 16$ carrefours de bord qui ne sont pas des coins (quatre sur chacun des quatre côtés). En chacun d'eux aboutissent **trois** rues. Dans un parcours fermé, chaque fois que le facteur arrive à un carrefour il en repart, donc le nombre total de passages sur les rues qui aboutissent à ce carrefour est **pair**. Comme chacune des trois rues est parcourue au moins une fois, et que $1 + 1 + 1 = 3$ est impair, au moins une des trois rues aboutissant à ce carrefour est parcourue **au moins deux fois**.

Une rue d'un bloc (un segment de $1$ km) n'a que deux extrémités, donc elle peut « servir » au plus deux de ces $16$ carrefours. Il faut donc au moins $16 / 2 = 8$ segments parcourus au moins deux fois. Le parcours est donc d'au moins
$$60 + 8 = 68 \text{ km.}$$

**Construction.** Sur chacun des quatre côtés du grand carré, les quatre carrefours de bord (hors coins) se suivent ; on **double** le segment entre le premier et le deuxième, et celui entre le troisième et le quatrième. Cela fait $4 \times 2 = 8$ segments doublés. Après doublement, en chaque carrefour aboutit un nombre pair de rues : $2$ aux coins, $4$ aux carrefours de bord (les deux segments doublés comptent chacun deux fois, donc $2 + 1 + 1 = 4$) et $4$ à l'intérieur. Le réseau reste connexe.

> **Théorème d'Euler (admis ici, démontré dans l'exercice « Parcourir chaque route une fois »).** Dans un réseau **connexe** (on peut aller de n'importe quel carrefour à n'importe quel autre) où, à chaque carrefour, aboutit un nombre **pair** de routes, il existe un circuit fermé qui emprunte **chaque route exactement une fois**.

Il existe donc un circuit fermé qui passe exactement une fois par chacun des $60 + 8 = 68$ segments, c'est-à-dire un parcours de $68$ km qui passe par toutes les rues.

**Conclusion :** la plus petite longueur est $68$ km.
