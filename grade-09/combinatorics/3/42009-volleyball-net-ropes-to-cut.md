---
id: "42009"
title: "Les cordes d'un filet de volley qu'on peut couper"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, arbre, maximum, quadrillage, connexite, construction]
adapted_from: null
see_also: ["42013"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задачи 30791 et 31099 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», гл. 13 «Графы-2», № 13 ; Иванов С.В., «Математический кружок», гл. 5 «Графы», № 31"
  url: "https://problems.ru/view_problem_details_new.php?id=30791"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30791.html"
---

## Statement

Un filet de volley est un rectangle quadrillé formé de petites cordes : chaque petite corde relie deux nœuds voisins. On coupe des petites cordes une à une, et on veut que le filet **ne se sépare jamais en plusieurs morceaux** (on doit pouvoir aller de n'importe quel nœud à n'importe quel autre en suivant les cordes restantes).

1. Le filet est un rectangle de $5 \times 10$ carreaux. Combien de petites cordes peut-on couper au maximum ?
2. Même question avec un rectangle de $50 \times 600$ carreaux.

## Hints

1. Commencez par compter les nœuds, puis les petites cordes.
2. Pour qu'un ensemble de nœuds reste « d'un seul morceau », il faut au moins autant de cordes que de nœuds, moins un.
3. Pour montrer qu'on peut atteindre ce maximum, gardez toutes les cordes horizontales et une seule colonne de cordes verticales.

## Solution

On note $m \times n$ les dimensions du rectangle : $m$ lignes de carreaux, $n$ colonnes.

*Compter.* Il y a $(m+1)(n+1)$ nœuds. Il y a $(m+1)\,n$ petites cordes horizontales (il y en a $n$ sur chacune des $m+1$ lignes de nœuds) et $m\,(n+1)$ verticales.

*Au moins $V - 1$ cordes restantes.* Si le filet reste d'un seul morceau avec $V$ nœuds, il reste au moins $V - 1$ cordes. En effet, choisissons un nœud $A$ et rangeons les autres dans l'ordre où l'on les atteint à partir de $A$ : d'abord ceux qui touchent $A$, puis ceux qui touchent l'un d'eux, etc. À chaque nœud autre que $A$, associons la corde par laquelle on l'atteint pour la première fois : ces cordes sont toutes différentes, car chacune est associée à celle de ses deux extrémités que l'on atteint en dernier. Il y a donc $V - 1$ cordes différentes au moins.

*On peut atteindre ce nombre.* Gardons toutes les cordes horizontales et, parmi les verticales, seulement celles de la colonne de gauche. Les nœuds de chaque ligne restent reliés par les cordes horizontales, et la colonne de gauche relie les lignes entre elles : le filet est d'un seul morceau. Il reste $(m+1)\,n + m$ cordes. Or $V - 1 = (m+1)(n+1) - 1 = (m+1)\,n + m$ : c'est exactement le minimum.

On peut donc couper au plus $E - (V - 1)$ cordes, où $E$ est le nombre initial de cordes.

**1.** Pour $5 \times 10$ : $V = 6 \times 11 = 66$ nœuds ; $E = 6 \times 10 + 5 \times 11 = 60 + 55 = 115$ cordes. On peut en couper $115 - 65 = \mathbf{50}$.

**2.** Pour $50 \times 600$ : $V = 51 \times 601 = 30\,651$ nœuds ; $E = 51 \times 600 + 50 \times 601 = 30\,600 + 30\,050 = 60\,650$ cordes. On peut en couper $60\,650 - 30\,650 = \mathbf{30\,000}$.

## Going further

Quand on ne peut plus couper aucune corde sans séparer le filet, il n'y a plus aucune boucle : le filet restant est ce qu'on appelle un *arbre*. Un arbre à $V$ nœuds a toujours exactement $V - 1$ cordes, quelle que soit sa forme.
