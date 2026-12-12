---
id: "41818"
title: "Dessiner d'un seul trait : rectangle, pentagone, hexagone"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, degre, parite, chemin-eulerien, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["0234", "41822", "41824", "41826"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31092 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 24 ; énoncé voisin : 35473. Adapté : la source demande le carré et l'hexagone ; ici rectangle, pentagone et hexagone, pour qu'une des trois figures soit possible"
  url: "https://problems.ru/view_problem_details_new.php?id=31092"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31092.html"
---

## Statement

Peut-on dessiner, **sans lever le crayon** et **sans repasser deux fois sur un même trait**, les figures suivantes :

a) un rectangle avec ses deux diagonales ;

b) un pentagone avec toutes ses diagonales ;

c) un hexagone avec toutes ses diagonales ?

## Hints

1. Quand le crayon arrive en un point du dessin sans que ce soit le début ni la fin du tracé, il doit aussi en repartir. Combien de traits partent alors de ce point ?
2. Compte, pour chaque sommet de la figure, le nombre de traits qui en partent. N'oublie pas les points où des diagonales se croisent.
3. Combien de points peuvent être le départ ou l'arrivée du tracé ? Pour la figure qui marche, cherche un tracé en faisant d'abord le tour, puis l'étoile.

## Solution

**Une règle.** Suivons le crayon pendant le tracé. Chaque fois qu'il passe par un point qui n'est ni le point de départ ni le point d'arrivée, il arrive par un trait et repart par un autre : les traits qui aboutissent en ce point sont donc utilisés **deux par deux**, et il y en a un nombre **pair**. Autrement dit, un point où aboutit un nombre **impair** de traits est forcément le départ ou l'arrivée. Il ne peut donc y avoir **au plus deux** tels points.

Aux points où deux diagonales se croisent, il arrive toujours un nombre pair de traits ($4$, ou $6$ au centre de l'hexagone régulier) : ce sont les sommets de la figure qui décident.

**a)** Dans le rectangle avec ses diagonales, chaque sommet voit arriver $3$ traits (deux côtés et une diagonale) : $4$ points ont un nombre impair de traits. C'est plus de deux. **Non.**

**b)** Dans le pentagone avec toutes ses diagonales, chaque sommet voit arriver $4$ traits (deux côtés et deux diagonales). La règle n'interdit rien, et en effet c'est possible. Appelons les sommets $A$, $B$, $C$, $D$, $E$ dans l'ordre. On fait le tour $A 	o B 	o C 	o D 	o E 	o A$, puis l'étoile $A 	o C 	o E 	o B 	o D 	o A$. Les $5$ côtés et les $5$ diagonales sont tracés une fois chacun. **Oui**, et on revient même au point de départ.

**c)** Dans l'hexagone avec toutes ses diagonales, chaque sommet voit arriver $5$ traits (deux côtés et trois diagonales) : $6$ points ont un nombre impair de traits. **Non.**

*Remarque.* C'est la même idée que pour les sept ponts de Königsberg. Et la règle marche dans l'autre sens : un dessin d'un seul tenant où tous les points ont un nombre pair de traits se trace toujours d'un seul trait, en revenant au départ.
