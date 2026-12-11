---
id: "41833"
title: "Vingt cartes dont les faces visibles sont toutes différentes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, degre, cycle, construction, reformulation]
adapted_from: null
see_also: ["41832"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31079 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 11"
  url: "https://problems.ru/view_problem_details_new.php?id=31079"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31079.html"
---

## Statement

On a $20$ cartes. Sur chaque carte, un nombre est écrit sur chacune des deux faces. Chaque entier de $1$ à $20$ apparaît **exactement deux fois** sur l'ensemble des $40$ faces (les deux exemplaires peuvent être sur la même carte).

Démontrer qu'on peut poser les $20$ cartes sur une table, chacune sur la face de son choix, de sorte que les $20$ nombres visibles soient tous différents (donc ce sont exactement les nombres de $1$ à $20$).

## Hints

1. Dessine un point pour chaque nombre de $1$ à $20$, et pour chaque carte un trait qui relie les deux nombres écrits sur ses faces. Combien de traits partent de chaque point ?
2. Les points se regroupent alors en boucles. Étudie une boucle.
3. Dans une boucle $a, b, c, \ldots, z$, pose les cartes de sorte que chaque carte montre l'un de ses nombres, sans que deux cartes montrent le même.

## Solution

Dessinons un point pour chaque nombre de $1$ à $20$ et, pour chaque carte, un trait entre les deux nombres écrits sur ses faces (si les deux nombres sont égaux, le trait revient sur son point). Chaque nombre apparaît deux fois, donc **de chaque point partent exactement deux traits** (ou un trait qui revient sur lui-même).

Une carte avec deux fois le même nombre $a$ : on la pose sur n'importe quelle face, elle montre $a$. Le nombre $a$ n'apparaît nulle part ailleurs (ses deux exemplaires sont sur cette carte), donc il n'y a pas de conflit.

Sinon, partons d'un nombre $a$ et d'une carte $(a, b)$, avec $b \neq a$. Le nombre $b$ apparaît sur une autre carte $(b, c)$, puis $c$ sur une autre carte $(c, d)$, et ainsi de suite. On continue ainsi jusqu'à revenir à $a$ : le nombre $a$ a son deuxième exemplaire sur une carte $(z, a)$, et la boucle se ferme. On a une boucle de cartes
$$(a, b),\ (b, c),\ (c, d),\ \ldots,\ (z, a).$$
Posons chaque carte de cette boucle de façon qu'elle montre **son premier nombre** : la première montre $a$, la deuxième $b$, la troisième $c$, ..., la dernière $z$. Les nombres visibles $a, b, c, \ldots, z$ sont les nombres de la boucle, tous différents.

On recommence avec une carte non encore posée, et ainsi de suite : les boucles utilisent des nombres tous différents d'une boucle à l'autre (chaque nombre n'est que dans une seule boucle). Toutes les cartes sont posées, et tous les nombres visibles sont différents.

**Conclusion :** on peut poser les cartes comme demandé.
