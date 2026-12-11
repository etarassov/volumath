---
id: "42309"
title: "Faire connaissance sans jamais trois personnes à égalité"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, degre, construction]
adapted_from: null
see_also: ["4602"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73751 ; журнал «Квант», 1973, № 8, задача М216 (Автор: Медников Л.Э.)"
  url: "https://problems.ru/view_problem_details_new.php?id=73751"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/73751.html"
---

## Statement

$n$ personnes ne se connaissent pas du tout. On veut présenter certaines de ces personnes les unes aux autres (« se connaître » est réciproque) de façon que **trois personnes n'aient jamais le même nombre de connaissances**.

Montrer que c'est possible quel que soit $n$.

## Hints

1. Il est impossible que tout le monde ait un nombre de connaissances différent (voir l'exercice 4602). On vise donc : chaque nombre apparaît au plus deux fois.
2. Numérotez les personnes de $1$ à $n$ et décidez que $i$ et $j$ se connaissent lorsque leurs numéros sont « assez proches ».
3. Essayez : $i$ et $j$ se connaissent si $|i - j| \leq n/2$. Calculez le nombre de connaissances de la personne $1$, de la personne $2$, etc.

## Solution

Numérotons les personnes de $1$ à $n$, notons $h$ le plus grand entier inférieur ou égal à $n/2$, et présentons $i$ à $j$ ($i \neq j$) exactement lorsque $|i - j| \leq h$ (ce qui revient à $|i - j| \leq n/2$, car $|i - j|$ est entier).

**Nombre de connaissances de la personne $i \leq h$.** Elle connaît toutes les personnes de numéro $1, 2, \ldots, i + h$ sauf elle-même (les numéros inférieurs à $i - h \leq 0$ n'existent pas, et $i + h \leq 2h \leq n$). Elle a donc $i + h - 1$ connaissances. Quand $i$ prend les valeurs $1, 2, \ldots, h$, ces nombres sont tous différents : $h, h + 1, \ldots, 2h - 1$.

**Symétrie.** La personne $n + 1 - i$ est dans la situation symétrique de la personne $i$ (on retourne la numérotation) : elle a le même nombre de connaissances que $i$.

**Bilan.**

- Si $n$ est pair, $n = 2h$ : les personnes $1, \ldots, h$ ont des nombres de connaissances tous différents, et les personnes $h + 1, \ldots, n$ les copient une par une. Chaque nombre apparaît exactement deux fois.
- Si $n$ est impair, $n = 2h + 1$ : même chose, avec en plus la personne du milieu, de numéro $h + 1$, qui connaît tout le monde, soit $2h$ personnes. C'est plus que $2h - 1$, le plus grand nombre de connaissances des autres : elle est seule à avoir ce nombre.

Dans les deux cas, un même nombre de connaissances n'est partagé que par deux personnes au plus. $\blacksquare$
