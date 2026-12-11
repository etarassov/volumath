---
id: "41661"
title: "Vingt perles, dix boîtes : le nombre de choix est une puissance de 2"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [denombrement, graphe, puissances-de-deux, reformulation, orientation]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98409 ; Турнир городов, 1999/2000 (автор Гришин А.). Énoncé vérifié par ordinateur sur 1 784 répartitions aléatoires (petits cas) : le nombre de choix est toujours une puissance de 2"
  url: "https://problems.ru/view_problem_details_new.php?id=98409"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98409.html"
---

## Statement

On a $20$ perles de dix couleurs, deux perles de chaque couleur. On les a rangées d'une façon quelconque dans $10$ boîtes (certaines boîtes peuvent contenir plusieurs perles, d'autres une seule).

On sait qu'il est possible de choisir **une perle dans chaque boîte** de façon que les dix perles choisies soient de dix couleurs différentes.

Montrer que le nombre de façons de faire ce choix est une puissance de $2$ (différente de $2^0 = 1$).

## Hints

1. Faites un dessin : une boîte est un point, une couleur est un segment qui relie les deux boîtes où se trouvent ses deux perles.
2. Choisir une perle dans chaque boîte revient à « orienter » chaque segment vers la boîte qui prend sa perle. Quelle condition sur chaque point ?
3. Combien de segments pour combien de points dans chaque morceau connexe du dessin ?
4. Que peut-on dire d'un point qui n'a qu'un seul segment ?

## Solution

**Le dessin.** Représentons chaque boîte par un point et chaque couleur par un segment qui relie les deux boîtes contenant ses deux perles (si les deux perles sont dans la même boîte, le segment est une boucle sur ce point). On a $10$ points et $10$ segments, et choisir une perle dans une boîte, c'est choisir un segment qui arrive à ce point. Un bon choix est donc : **chaque point reçoit exactement un segment, et chaque segment est reçu par exactement un point** (les dix perles choisies sont de couleurs différentes).

**Chaque morceau a autant de segments que de points.** Prenons un morceau connexe du dessin, avec $v$ points et $e$ segments. Les $v$ perles choisies dans ses boîtes ont des couleurs différentes, et ces couleurs sont celles de segments du morceau : donc $e \geq v$. Sur le dessin entier, il y a autant de segments que de points ($10$), donc l'égalité $e = v$ a lieu dans chaque morceau.

**Un morceau connexe avec $e = v$ contient exactement un cycle** (boucle et paire de segments entre deux mêmes points comptées comme des cycles) : un morceau connexe à $v$ points a au moins $v - 1$ segments pour être connexe, et le segment supplémentaire ferme un seul cycle.

**Combien de bons choix dans un morceau ?**

- Un point qui n'a qu'un seul segment (une « feuille ») doit prendre ce segment, c'est forcé. On retire ce point et ce segment : le point voisin n'est plus concerné par ce segment, et on recommence. On enlève ainsi, de proche en proche, tous les points qui ne sont pas sur le cycle, sans aucune liberté de choix.
- Il reste le cycle, où chaque point a exactement deux segments (la boucle compte pour une perle chacune des deux perles de la boîte). Chaque point doit prendre un des deux segments du cycle et chaque segment doit être pris par un point : on peut faire « tourner » tous les choix dans un sens ou dans l'autre, et ce sont les deux seules possibilités. Il y a $2$ choix (pour une boucle : choisir l'une des deux perles ; pour deux boîtes reliées par deux couleurs : deux façons).

Ainsi chaque morceau connexe donne **exactement $2$ choix**, indépendamment des autres morceaux.

**Conclusion.** S'il y a $k$ morceaux connexes, le nombre total de choix est $2^k$. Comme il existe au moins un bon choix, il y a au moins un morceau ($k \geq 1$) : c'est une puissance de $2$ au moins égale à $2$. $\square$
