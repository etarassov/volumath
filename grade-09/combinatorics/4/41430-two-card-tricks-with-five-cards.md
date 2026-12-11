---
id: "41430"
title: "Deux tours de cartes avec cinq cartes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [permutations, cartes, principe-des-tiroirs, strategie]
adapted_from: null
see_also: []
same_as: ["5814"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98399 ; Турнир городов, 19-й турнир (1997/98), весенний тур, 10-11 класс, задача 6 ; «Квант», 1998, № 3, М1644 (автор Г.А. Гальперин)"
  url: "https://problems.ru/view_problem_details_new.php?id=98399"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98399.html"
---

## Statement

Deux complices présentent un tour de cartes avec un jeu de $52$ cartes ($4$ couleurs, $13$ valeurs par couleur), bien mélangé par un spectateur.

a) Le premier complice tire $5$ cartes, les regarde, puis les pose en ligne de gauche à droite : l'une face cachée, les quatre autres face visible. Le second complice, qui n'a rien vu d'autre, regarde la ligne et annonce la carte cachée. Montrer que les deux complices peuvent se mettre d'accord à l'avance pour que le second devine toujours juste.

b) Dans le second tour, le premier complice tire $5$ cartes, en pose **quatre** face visible en ligne de gauche à droite et garde la cinquième dans sa poche. Le second complice doit annoncer la carte restée dans la poche. Les complices peuvent-ils, cette fois encore, toujours réussir ?

## Hints

1. En a), il y a $5 \times 4 \times 3 \times 2 \times 1 = 120$ façons d'ordonner cinq cartes, et seulement $52$ cartes dans le jeu.
2. En b), quatre cartes ne s'ordonnent que de $24$ façons. Mais le premier complice peut choisir quelle carte il garde. Parmi $5$ cartes, deux ont toujours la même couleur.
3. Place les $13$ valeurs d'une couleur sur un cercle, comme les heures d'une horloge. Entre deux valeurs, en tournant dans un sens ou dans l'autre, l'écart est au plus $6$.
4. Les trois dernières cartes posées, rangées dans un certain ordre, peuvent coder un nombre de $1$ à $6$.

## Solution

**a)** À l'avance, les complices numérotent les $52$ cartes de $1$ à $52$, et numérotent de $1$ à $120$ les $120$ façons d'ordonner cinq objets.

Le premier complice tire ses $5$ cartes et décide d'en cacher une, n'importe laquelle ; elle porte un numéro $x$ entre $1$ et $52$. Il appelle « objets $1$, $2$, $3$, $4$ » les quatre autres cartes, rangées par numéros croissants, et « objet $5$ » la carte cachée. Il pose alors les cinq cartes en suivant l'ordre numéro $x$.

Le second complice voit les quatre cartes visibles, donc il sait laquelle est l'objet $1$, l'objet $2$, etc. ; il voit aussi la place de la carte cachée, l'objet $5$. Il reconnaît donc l'ordre utilisé, en déduit son numéro $x$, donc la carte cachée. Cela marche car $52 \leq 120$ : chaque carte a son propre ordre.

**b) Oui, c'est possible.** Parmi les $5$ cartes, il y a $4$ couleurs seulement, donc deux cartes $P$ et $Q$ ont la même couleur (principe des tiroirs).

À l'avance, les complices rangent les $13$ valeurs sur un cercle, dans l'ordre $1, 2, \ldots, 13$ (l'as vaut $1$, le valet $11$, la dame $12$, le roi $13$), comme les heures d'une horloge à $13$ heures. Pour aller d'une valeur à une autre dans le sens des aiguilles d'une montre, il faut avancer d'un certain nombre de pas ; d'une valeur $u$ à une valeur $v$ et de $v$ à $u$, les deux nombres de pas ont pour somme $13$. L'un des deux est donc au plus $6$.

Le premier complice choisit, entre $P$ et $Q$, celle à partir de laquelle on atteint l'autre en $p \leq 6$ pas dans le sens des aiguilles d'une montre. Disons que c'est $P$ : il **garde $Q$ dans sa poche** et pose $P$ en premier, à gauche.

Il reste à transmettre le nombre $p$, entre $1$ et $6$. Les complices ont numéroté à l'avance de $1$ à $6$ les $6$ ordres possibles de trois objets « petit, moyen, grand ». Le premier complice ordonne les trois autres cartes selon un ordre fixé à l'avance (par exemple par numéro de $1$ à $52$) pour savoir laquelle est petite, moyenne ou grande, et les pose à droite de $P$ dans l'ordre numéro $p$.

Le second complice lit la couleur et la valeur de la première carte $P$ : la carte cachée a la même couleur. Il lit l'ordre des trois autres cartes, donc $p$. Il avance de $p$ pas sur l'horloge à partir de la valeur de $P$ et obtient la valeur de $Q$.

**Réponse : a) oui ; b) oui, les complices peuvent toujours réussir.**
