---
id: "41558"
title: "Une ligne brisée fermée à 7 segments qui se recoupe"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [double-comptage, majoration, construction, polygone, points-d-intersection]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116146 ; Московская математическая регата, 2010/11, 7 класс, задача 7.2.2"
  url: "https://problems.ru/view_problem_details_new.php?id=116146"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/116146.html"
---

## Statement

Une ligne brisée fermée est formée de $7$ segments mis bout à bout, le dernier revenant au point de départ du premier. Elle peut se recouper elle-même : un point où deux de ses segments se croisent s'appelle un point d'auto-intersection.

Quel est le plus grand nombre possible de points d'auto-intersection ? On suppose que trois segments ne passent jamais par un même point.

## Hints

1. Fixe un segment $[AB]$. Avec quels segments de la ligne peut-il se croiser ? Pense aux deux segments qui partent de $A$ et de $B$.
2. Un segment contient donc au plus $4$ points d'auto-intersection. Mais chaque point appartient à deux segments.
3. Pour un exemple, pense à une étoile dessinée d'un seul trait.

## Solution

**Une majoration.** Prenons un segment $[AB]$ de la ligne. Il ne peut pas croiser les deux segments qui le prolongent en $A$ et en $B$, puisqu'il les touche déjà à son extrémité : deux segments qui partagent une extrémité et ne sont pas alignés ne se rencontrent qu'en ce point. Il reste $7 - 1 - 2 = 4$ segments, donc $[AB]$ contient au plus $4$ points d'auto-intersection.

Additionnons sur les $7$ segments : on obtient au plus $7 \times 4 = 28$. Mais chaque point d'auto-intersection est sur exactement deux segments, il a donc été compté deux fois. Le nombre de points d'auto-intersection est au plus $28 : 2 = 14$.

**Un exemple avec $14$ points.** On place $7$ points régulièrement sur un cercle, numérotés $0, 1, \ldots, 6$, et on les relie de trois en trois : $0 \to 3 \to 6 \to 2 \to 5 \to 1 \to 4 \to 0$. On obtient une étoile à sept branches dans laquelle chaque segment coupe les $4$ segments qui ne le touchent pas.

![Une étoile à sept branches tracée d'un seul trait : les quatorze points d'auto-intersection sont marqués en rouge](41558-figure-1.svg)

**Réponse.** Le plus grand nombre possible est $14$.

## Going further

Le même raisonnement donne, pour une ligne fermée à $n$ segments avec $n$ impair, au plus $\frac{n(n-3)}{2}$ points d'auto-intersection, et l'étoile obtenue en reliant les points de $\frac{n-1}{2}$ en $\frac{n-1}{2}$ atteint ce maximum. Pour $n$ pair, le maximum est plus petit : c'est une question nettement plus difficile.
