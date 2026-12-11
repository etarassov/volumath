---
id: "41334"
title: "Deux députés à égale distance avant et après la pause"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [permutations, restes, somme, raisonnement-par-l-absurde, cercle]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35181 ; источник не указан (web-сайт)"
  url: "https://problems.ru/view_problem_details_new.php?id=35181"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35181.html"
---

## Statement

Autour d'une table ronde, $2n$ députés tiennent une réunion. Après une pause, les mêmes $2n$ députés se
rasseyent autour de la table, mais dans un autre ordre.

Démontrer qu'il existe deux députés $X$ et $Y$ tels que le nombre de personnes assises entre $X$ et $Y$
(en tournant dans le sens des aiguilles d'une montre, de $X$ vers $Y$) soit le même avant et après la
pause.

## Hints

1. Numérote les places de $0$ à $2n - 1$ dans le sens des aiguilles d'une montre. De combien de places
   chaque député a-t-il avancé (modulo $2n$) en se rasseyant ?
2. Si deux députés ont avancé du même nombre de places, ils répondent à la question. Que se passe-t-il
   si ce n'est jamais le cas ?
3. Compare la somme de tous les décalages au total des numéros de places.

## Solution

**Les décalages.** Numérotons les places $0, 1, \ldots, 2n - 1$ dans le sens des aiguilles d'une montre,
et numérotons les députés par la place qu'ils occupaient avant la pause. Le député $i$ s'est ensuite
assis à la place $s_i$. Appelons **décalage** de $i$ le reste $a_i$ de la division de $s_i - i$ par $2n$ :
c'est un entier compris entre $0$ et $2n - 1$.

**Premier cas : deux décalages égaux.** Si $a_i = a_j$ pour deux députés $i \neq j$, alors
$s_j - s_i$ et $j - i$ ont le même reste modulo $2n$ : en tournant dans le sens des aiguilles d'une
montre, la distance de $i$ à $j$ est la même avant et après la pause. Le nombre de personnes assises
entre eux est le même : la propriété est vraie.

**Deuxième cas : tous les décalages sont différents.** Les $2n$ décalages $a_0, \ldots, a_{2n-1}$ sont
alors les entiers $0, 1, \ldots, 2n - 1$ dans un certain ordre, et leur somme est
$$0 + 1 + \cdots + (2n - 1) = n(2n - 1) = 2n \cdot n - n.$$
D'un autre côté, $a_i$ est congru à $s_i - i$ modulo $2n$, donc
$$a_0 + \cdots + a_{2n-1} \equiv (s_0 + \cdots + s_{2n-1}) - (0 + 1 + \cdots + (2n-1)) \pmod{2n}.$$
Les $s_i$ sont les numéros de toutes les places, chacun une fois : leur somme est aussi
$0 + 1 + \cdots + (2n-1)$. La somme des décalages est donc un multiple de $2n$. Mais
$n(2n-1) = 2n \cdot n - n$ n'est pas un multiple de $2n$, car $0 < n < 2n$. Contradiction : ce
deuxième cas n'arrive jamais.

**Conclusion.** Deux députés ont forcément le même décalage, et ils conviennent.

*Remarque.* Le nombre pair est indispensable : pour $3$ ou $5$ députés, on peut trouver des
changements de place pour lesquels aucune telle paire n'existe.
