---
id: "42301"
title: "Deux tours de tournoi, et m équipes qui ne se sont jamais rencontrées"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, cycle, parite, appariement, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64514 ; журнал «Квант», 1986, № 6, задача М987 (Автор: Бона М.) ; Турнир городов, 1985/86, весенний тур, 7-8 класс, задача 5 (версия с 20 командами, задача 97897)"
  url: "https://problems.ru/view_problem_details_new.php?id=64514"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/64514.html"
---

## Statement

Un tournoi réunit $2m$ équipes. Au premier tour, toutes les équipes jouent : $m$ matchs ont lieu, chaque équipe jouant exactement une fois. Au second tour, toutes les équipes jouent de nouveau : $m$ autres matchs ont lieu, et deux équipes qui se sont déjà rencontrées au premier tour ne se retrouvent pas face à face.

Montrer qu'après ces deux tours, on peut choisir $m$ équipes telles que deux quelconques d'entre elles ne se sont pas encore rencontrées.

## Hints

1. Représentez chaque équipe par un point et reliez par un trait deux équipes qui se sont rencontrées. Combien de traits partent de chaque point ?
2. Partez d'une équipe, allez chez son adversaire du premier tour, puis chez l'adversaire de celui-ci au second tour, puis au premier tour, et ainsi de suite. Que se passe-t-il à la fin ?
3. Les traits alternent entre « premier tour » et « second tour » le long d'un circuit fermé. Que peut-on dire du nombre d'équipes d'un circuit ?
4. Dans chaque circuit, gardez une équipe sur deux.

## Solution

Dessinons un point par équipe et un trait entre deux équipes qui se sont rencontrées (au premier ou au second tour). Chaque équipe a joué exactement deux matchs, contre deux adversaires différents (on ne rejoue pas le même adversaire), donc **de chaque point partent exactement deux traits**.

Partons d'une équipe $E_1$ et suivons les traits : on va chez son adversaire du premier tour $E_2$, puis chez l'adversaire de $E_2$ au second tour $E_3$, puis chez l'adversaire de $E_3$ au premier tour, etc. Comme chaque équipe a seulement deux traits, on ne peut jamais « bifurquer » : quand on arrive chez une équipe nouvelle, un seul trait est disponible pour repartir. Comme il y a un nombre fini d'équipes, on finit par arriver chez une équipe déjà visitée, et ce ne peut être que $E_1$ (toute autre équipe visitée a déjà ses deux traits utilisés). On a donc trouvé un **circuit fermé**. En recommençant avec une équipe qui n'est pas dans ce circuit, on découpe toutes les équipes en circuits fermés, sans équipe commune.

Dans un circuit, les traits sont alternativement des matchs du premier tour et du second tour. Pour revenir au point de départ, on fait donc un nombre pair de pas : **chaque circuit contient un nombre pair d'équipes**, disons $2k$ équipes.

Numérotons les équipes de chaque circuit dans l'ordre du parcours et gardons celles de numéro impair : une sur deux. Deux équipes gardées ne sont jamais voisines dans le circuit ; comme les seules rencontres sont celles des voisins d'un circuit, **elles ne se sont pas rencontrées**. Un circuit de $2k$ équipes fournit $k$ équipes gardées, donc au total on garde la moitié de toutes les équipes, soit $m$ équipes, dont deux quelconques ne se sont jamais rencontrées. $\blacksquare$

## Going further

Avec trois tours, le résultat devient faux : pour $2m = 4$ équipes, trois tours font jouer tous les matchs possibles ($6$ matchs), et il n'existe plus deux équipes qui ne se sont pas rencontrées.
