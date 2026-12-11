---
id: "41842"
title: "Trente points, combien de segments sans triangle ni carré complet ?"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [graphe, degre, maximum, majoration, construction, principe-extremal, triangle]
adapted_from: null
see_also: ["8668"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31104 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 36"
  url: "https://problems.ru/view_problem_details_new.php?id=31104"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31104.html"
---

## Statement

On place $30$ points et l'on trace des segments entre certains couples de points (au plus un segment entre deux points).

a) Quel est le plus grand nombre de segments possible si l'on ne veut **aucun triangle** (trois points reliés deux à deux) ?

b) Quel est le plus grand nombre de segments possible si l'on ne veut **aucun groupe de quatre points** reliés deux à deux ?

## Hints

1. Choisis le point $A$ qui a le plus grand degré (le plus de segments), disons $n$. Regarde l'ensemble de ses $n$ voisins.
2. a) Deux voisins de $A$ peuvent-ils être reliés ? Que dire alors du nombre total de segments ?
3. a) Pour l'exemple, coupe les points en deux groupes.
4. b) Parmi les $n$ voisins de $A$, il n'y a pas de triangle : utilise a).
5. b) Pour l'exemple, coupe les points en trois groupes.

## Solution

**a) Réponse : $225$.**

*Majoration.* Soit $A$ un point de degré maximal $n$ et $N$ l'ensemble de ses $n$ voisins. Deux points de $N$ ne peuvent pas être reliés, sinon ils formeraient un triangle avec $A$. Donc **tout segment a une extrémité en dehors de $N$**. Il y a $30 - n$ points hors de $N$, chacun de degré au plus $n$, d'où au plus $n(30 - n)$ segments. Or
$$n(30 - n) = 225 - (n - 15)^2 \leqslant 225.$$

*Exemple.* Partageons les $30$ points en deux groupes de $15$ et traçons tous les segments entre un point d'un groupe et un point de l'autre : $15 \times 15 = 225$ segments. Il n'y a pas de triangle : trois points parmi deux groupes, deux sont dans le même groupe et ne sont pas reliés.

**b) Réponse : $300$.**

*Majoration.* Reprenons $A$ de degré maximal $n$ et $N$ l'ensemble de ses $n$ voisins. Parmi les points de $N$, il n'y a pas de triangle (sinon avec $A$ on aurait quatre points reliés deux à deux). Le raisonnement de la partie a) vaut pour un nombre quelconque $m$ de points : sans triangle, il y a au plus $d(m - d) \leqslant m^2/4$ segments, où $d$ est le degré maximal. Pour les $n$ points de $N$, cela fait au plus $n^2/4$ segments à l'intérieur de $N$. Les autres segments ont une extrémité hors de $N$ : il y en a au plus $n(30 - n)$. Au total, le nombre de segments est au plus
$$\frac{n^2}{4} + n(30 - n) = 300 - \frac{3}{4}\,(n - 20)^2 \leqslant 300.$$

*Exemple.* Partageons les $30$ points en trois groupes de $10$ et traçons tous les segments entre deux points de groupes différents : $3 \times 10 \times 10 = 300$ segments. Parmi quatre points, deux sont dans le même groupe (principe des tiroirs) et ne sont pas reliés.

**Conclusion :** a) $225$ ; b) $300$.
