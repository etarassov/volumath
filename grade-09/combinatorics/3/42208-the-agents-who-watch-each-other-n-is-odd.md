---
id: "42208"
title: "Les agents secrets qui se surveillent : n est impair"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, graphe-oriente, cycle, congruences, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35146 ; источник не указан на странице задачи ; énoncé formalisé par f(f(i)) = i + 1"
  url: "https://problems.ru/view_problem_details_new.php?id=35146"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35146.html"
---
## Statement

Un service secret emploie $n$ agents, numérotés $1, 2, \ldots, n$. Chaque agent surveille exactement un autre agent (et un agent peut être surveillé par plusieurs autres, ou par aucun).

L'agent $1$ surveille celui qui surveille l'agent $2$, l'agent $2$ surveille celui qui surveille l'agent $3$, et ainsi de suite, jusqu'à l'agent $n$ qui surveille celui qui surveille l'agent $1$.

Autrement dit, si on note $f(i)$ l'agent que surveille l'agent $i$, alors $f(f(i)) = i + 1$ pour $i = 1, \ldots, n-1$ et $f(f(n)) = 1$.

Montrer que $n$ est impair.

## Hints

1. Dessine une flèche de chaque agent vers l'agent qu'il surveille. Que se passe-t-il quand on suit deux flèches à la fois, à partir de l'agent $1$ ?
2. Pour numéroter, on peut considérer les agents autour d'un cercle, et le passage de $i$ à $i+1$ comme un « décalage ». Montre que si $f(1) = k$, alors $f$ a la même forme pour tous les agents : $f(2)$, $f(3)$, … se déduisent de $k$.
3. Le résultat final est une relation du type $2c \equiv 1$ modulo $n$ : peut-on avoir cela si $n$ est pair ?

## Solution

Rangeons les agents sur un cercle : après l'agent $n$ vient l'agent $1$. Notons $s(i)$ l'agent suivant, c'est-à-dire $s(i) = i + 1$, avec $s(n) = 1$. L'hypothèse s'écrit $f(f(i)) = s(i)$ pour tout $i$.

**Étape 1 : $f$ commute avec le décalage.** Appliquons $f$ aux deux membres de $f(f(i)) = s(i)$ :
$$f\bigl(s(i)\bigr) = f\bigl(f(f(i))\bigr) = s\bigl(f(i)\bigr),$$
où l'on a utilisé l'hypothèse appliquée à l'agent $f(i)$ : $f(f(f(i))) = s(f(i))$. Ainsi, quand on passe de $i$ au suivant, $f(i)$ passe aussi au suivant : $f(i+1) = f(i) + 1$ (en revenant à $1$ après $n$).

**Étape 2 : la forme de $f$.** Posons $f(1) = k$. D'après l'étape 1, $f(2) = k + 1$, $f(3) = k + 2$, …, c'est-à-dire que $f(i)$ s'obtient en avançant de $c = k - 1$ places sur le cercle à partir de $i$. En termes de numéros, $f(i) \equiv i + c \pmod n$.

**Étape 3 : conclusion.** On a alors $f(f(i)) \equiv i + 2c \pmod n$. Mais $f(f(i)) = i + 1$ pour tout $i$. Donc $2c \equiv 1 \pmod n$, c'est-à-dire que $2c - 1$ est un multiple de $n$.

Le nombre $2c - 1$ est impair. Un multiple de $n$ qui est impair ne peut exister que si $n$ est impair (si $n$ était pair, tous ses multiples seraient pairs).

**Conclusion.** $n$ est impair.
