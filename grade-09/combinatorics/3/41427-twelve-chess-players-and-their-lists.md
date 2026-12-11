---
id: "41427"
title: "Douze joueurs d'échecs et leurs listes"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [tournoi, graphe, double-comptage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31373 ; Иванов С.В., «Математический кружок», гл. 14 «Разные задачи», задача 29"
  url: "https://problems.ru/view_problem_details_new.php?id=31373"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/31373.html"
---

## Statement

$12$ joueurs d'échecs disputent un tournoi où chacun joue une partie contre chacun des autres (une partie peut être nulle). Ensuite, chaque joueur écrit $12$ listes :

- la première liste ne contient que lui-même ;
- la liste numéro $k + 1$ contient tous les joueurs de la liste numéro $k$, plus tous ceux que ces joueurs ont battus.

Il se trouve que, pour **chaque** joueur, la $12$e liste est différente de la $11$e.

Combien y a-t-il eu de parties nulles ?

## Hints

1. Chaque liste contient la précédente. Si deux listes consécutives sont égales, que se passe-t-il ensuite ?
2. Si la $12$e liste est différente de la $11$e, combien de noms ajoute-t-on à chaque étape, au minimum ? Combien de noms y a-t-il en tout ?
3. Que dire alors de la deuxième liste ? Combien de parties chaque joueur a-t-il gagnées ?

## Solution

Fixons un joueur $A$ et regardons ses listes. Chaque liste contient la précédente.

Si deux listes consécutives étaient égales, la liste suivante serait encore la même (on ajoute les joueurs battus par les mêmes personnes), et ainsi de suite : toutes les listes suivantes seraient égales. Comme la $12$e est différente de la $11$e, aucune liste n'est égale à la précédente : chacune contient **au moins un nom de plus** que la précédente.

La première liste a $1$ nom, et en $11$ étapes on ajoute au moins $11$ noms. Comme il n'y a que $12$ joueurs, on ajoute **exactement** un nom à chaque étape. En particulier, la deuxième liste a exactement $2$ noms : $A$ et les joueurs battus par $A$. Donc **$A$ a battu exactement un joueur.**

Ceci vaut pour chacun des $12$ joueurs : chacun a gagné exactement une partie. Il y a donc eu $12$ parties gagnées par quelqu'un (une partie gagnée a un seul vainqueur).

Le nombre total de parties est $\frac{12 \times 11}{2} = 66$. Les parties qui n'ont pas de vainqueur sont nulles :
$$66 - 12 = 54.$$

**Il y a eu $54$ parties nulles.**

## Going further

Une telle situation existe vraiment : asseyons les joueurs en cercle, chacun bat son voisin de droite, et toutes les autres parties sont nulles. Les listes de chaque joueur grandissent alors d'un nom à chaque étape, le long du cercle.
