---
id: "41814"
title: "Deux mille un abonnés reliés à n autres"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [parite, graphe, degre, construction, double-comptage]
adapted_from: null
see_also: ["4214", "41810"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35598 ; сайт «Криптография» (cryptography.ru)"
  url: "https://problems.ru/view_problem_details_new.php?id=35598"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35598.html"
---

## Statement

Dans un réseau de communication, $2001$ abonnés sont reliés entre eux, deux à deux, par des lignes directes. Chaque abonné est relié à exactement $n$ autres abonnés.

Déterminer toutes les valeurs possibles de $n$.

## Hints

1. Compte le nombre de couples d'abonnés reliés. Que dire de $2001\,n$ ?
2. Pour montrer qu'une valeur de $n$ convient, place les abonnés en cercle.

## Solution

**Condition nécessaire.** Comptons les « bouts de ligne » : il y en a $2001\,n$ (chaque abonné en a $n$). Chaque ligne a deux bouts, donc $2001\,n$ est pair. Comme $2001$ est impair, **$n$ est pair**.

**Les valeurs paires conviennent.** Soit $n = 2t$ avec $t$ entier, $0 \leqslant t \leqslant 1000$. Plaçons les $2001$ abonnés sur un cercle, régulièrement espacés, et relions chaque abonné aux $t$ abonnés les plus proches dans le sens des aiguilles d'une montre, et aux $t$ plus proches dans l'autre sens. Ces $2t \leqslant 2000$ abonnés sont tous différents de lui et distincts entre eux, et si $A$ est relié à $B$ de cette façon, alors $B$ est relié à $A$. Chaque abonné est donc relié à exactement $2t = n$ autres.

**Conclusion :** $n$ peut être n'importe quel nombre pair de $0$ à $2000$, et seulement ceux-là.
