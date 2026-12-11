---
id: "41413"
title: "Un tournoi de volley où tous les scores diffèrent"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [tournoi, principe-des-tiroirs, somme]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60364 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», 2002, гл. 2 «Комбинаторика», § 2, задача 02.030"
  url: "https://problems.ru/view_problem_details_new.php?id=60364"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60364.html"
---

## Statement

Dans un tournoi de volley-ball, chaque équipe rencontre une fois chacune des autres. Une victoire rapporte $1$ point, une défaite $0$ (il n'y a pas de match nul).

On sait qu'à un certain moment du tournoi, toutes les équipes avaient des nombres de points différents.

Combien de points l'avant-dernière équipe a-t-elle à la fin du tournoi, et quel a été le résultat de son match contre l'équipe gagnante ?

## Hints

1. Appelle $n$ le nombre d'équipes. Combien de points chaque équipe peut-elle avoir au plus ? Combien de valeurs différentes possibles ?
2. Si $n$ équipes ont des scores tous différents, quelle est la plus petite somme possible de ces scores ?
3. Combien de points ont été distribués quand tous les matchs sont joués ?

## Solution

Soit $n$ le nombre d'équipes. Une équipe joue $n - 1$ matchs, donc ses points vont de $0$ à $n - 1$.

**Au moment considéré.** Les $n$ équipes ont des scores différents, compris entre $0$ et $n - 1$. Il n'y a que $n$ valeurs possibles, donc les scores sont exactement $0, 1, 2, \ldots, n-1$. Leur somme vaut
$$0 + 1 + \cdots + (n-1) = \frac{n(n-1)}{2}.$$

Or chaque match joué distribue exactement $1$ point. Il y a donc eu $\frac{n(n-1)}{2}$ matchs joués, ce qui est le nombre total de matchs du tournoi. **Ce moment est la fin du tournoi.**

**À la fin.** Les scores sont $0, 1, \ldots, n-1$. L'équipe gagnante a $n - 1$ points : elle a gagné tous ses matchs. L'avant-dernière équipe a $1$ point. Elle a forcément perdu contre l'équipe gagnante, qui n'a perdu aucun match.

(Elle a d'ailleurs battu la dernière équipe, qui a $0$ point.)

**L'avant-dernière équipe a $1$ point, et elle a perdu contre l'équipe gagnante.**
