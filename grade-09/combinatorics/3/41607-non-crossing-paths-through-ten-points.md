---
id: "41607"
title: "Des lignes brisées sans croisement par dix points d'un cercle"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, principe-multiplicatif, cercle, puissances-de-deux, geometrie-combinatoire]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 58313 ; Прасолов В.В., «Задачи по планиметрии», 2001, гл. 27, § 2, задача 27.007"
  url: "https://problems.ru/view_problem_details_new.php?id=58313"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/58313.html"
---

## Statement

On a marqué dix points sur un cercle. Combien existe-t-il de lignes brisées **ouvertes** à
neuf segments, qui passent une fois et une seule par chacun des dix points, et qui ne se
coupent pas elles-mêmes ?

Une ligne brisée ne dépend pas du sens de parcours : la ligne $P_1 P_2 \ldots P_{10}$ et la
ligne $P_{10} P_9 \ldots P_1$ sont la même.

## Hints

1. Fais l'essai avec quatre points, puis cinq. Parcours la ligne depuis une de ses extrémités.
2. Après avoir parcouru les premiers points, regarde ceux qui sont déjà visités sur le cercle :
   forment-ils un arc d'un seul tenant ?
3. Si le point suivant n'est pas voisin de cet arc, la ligne coupera forcément l'un de ses
   segments plus tard. Combien de choix reste-t-il alors à chaque étape ?

## Solution

Parcourons la ligne depuis une de ses extrémités, et regardons à chaque étape l'ensemble des
points déjà visités.

**Les points visités forment toujours un arc.** Supposons qu'à un moment les points visités
forment un arc $A$ de points consécutifs du cercle, et que la ligne saute vers un point $Q$ qui
n'est voisin d'aucune des deux extrémités de $A$. Alors, de chaque côté de la corde qui va du
dernier point visité à $Q$, il reste des points non visités. La ligne devra aller les chercher
tous, donc à un moment passer d'un côté à l'autre de cette corde et la couper. Une ligne sans
croisement ne fait donc jamais un tel saut : à chaque étape, le nouveau point est l'un des deux
voisins de l'arc déjà parcouru, et les points visités forment encore un arc.

Réciproquement, si l'on choisit toujours le nouveau point juste à côté de l'arc déjà parcouru,
chaque nouveau segment reste du côté de l'arc et ne coupe aucun des segments précédents.

**Le décompte.** On choisit le point de départ : $10$ choix. Puis chacun des $8$ points
suivants, du deuxième au neuvième, se choisit parmi les $2$ voisins de l'arc : $2$ choix. Le
dixième point est imposé : c'est le seul qui reste. On obtient $10 \times 2^8 = 2\,560$
parcours.

Chaque ligne brisée a été comptée deux fois, une fois depuis chacune de ses extrémités. Le
nombre de lignes brisées est donc

$$\frac{10 \times 2^8}{2} = 1\,280 .$$

**Il y a $1\,280$ lignes brisées.**

## Going further

Avec $n$ points, la même méthode donne $n \times 2^{n-3}$ lignes brisées (pour $n \geq 3$).
Vérifie sur $n = 4$ : on trouve $8$ lignes, que l'on peut toutes dessiner.
