---
id: "41835"
title: "Un réseau de dix postes qui résiste à deux pannes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, degre, connexite, minimum, minoration, construction, polyedre]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35585 ; сайт «Криптография» (cryptography.ru), автор П.А. Кожевников"
  url: "https://problems.ru/view_problem_details_new.php?id=35585"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35585.html"
---

## Statement

On veut relier $10$ postes par un réseau de liaisons directes (une liaison relie deux postes) de sorte que, même si **deux** postes quelconques tombent en panne, les postes restants puissent encore communiquer entre eux, éventuellement en passant par d'autres postes.

Quel est le plus petit nombre de liaisons nécessaire ?

## Hints

1. Si un poste n'a que deux liaisons, vers $B$ et $C$, que se passe-t-il quand $B$ et $C$ tombent en panne ?
2. En déduire combien de liaisons doit avoir chaque poste, puis un minimum pour le total.
3. Pour construire un réseau qui convient, pense à un solide : un prisme dont les bases sont des pentagones.

## Solution

**Minimum.** Chaque poste $A$ doit avoir **au moins trois liaisons**. En effet, si $A$ n'en avait que deux, vers $B$ et $C$ (ou moins), la panne de $B$ et de $C$ isolerait $A$ du reste du réseau, qui compte encore $7$ autres postes en état de marche. 

Comptons les liaisons : chaque poste en a au moins $3$, donc la somme des nombres de liaisons des postes est au moins $10 \times 3 = 30$. Chaque liaison a deux extrémités : le nombre de liaisons est au moins $30 / 2 = 15$.

**Un réseau à $15$ liaisons convient.** Prenons les $10$ sommets d'un **prisme à base pentagonale** et ses $15$ arêtes ($5$ + $5$ pour les deux pentagones, $5$ arêtes verticales qui joignent les sommets correspondants).

Supposons que deux postes tombent en panne.

- *Si les deux sont dans le même pentagone,* les $5$ postes de l'autre pentagone restent reliés entre eux (c'est un cycle), et chacun des $3$ postes restants du pentagone touché est relié à son correspondant de l'autre pentagone : tout le monde communique.
- *Si l'un est dans le pentagone du haut et l'autre dans celui du bas,* les $4$ postes restants du haut sont encore reliés entre eux (un pentagone privé d'un sommet reste d'un seul tenant), de même pour le bas. De plus, il y a $5$ arêtes verticales et au plus $2$ sont touchées par les pannes : il en reste au moins une qui relie le haut au bas. Tout le monde communique.

**Conclusion :** le plus petit nombre de liaisons est $15$.
