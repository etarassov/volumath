---
id: "41818"
title: "Dessiner d'un seul trait : le carré et ses diagonales"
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
  reference: "problems.ru, задача 31092 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 24 ; énoncé voisin : 35473"
  url: "https://problems.ru/view_problem_details_new.php?id=31092"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31092.html"
---

## Statement

Peut-on dessiner, **sans lever le crayon** et **sans repasser deux fois sur un même trait**, les figures suivantes :

a) un carré avec ses deux diagonales ;

b) un hexagone avec toutes ses diagonales ?

## Hints

1. Quand le crayon arrive en un point du dessin sans que ce soit le début ni la fin du tracé, il doit aussi en repartir. Combien de traits partent alors de ce point ?
2. Compte, pour chaque sommet de la figure, le nombre de traits qui en partent.
3. Combien de points peuvent être le départ ou l'arrivée du tracé ?

## Solution

**Une règle.** Suivons le crayon pendant le tracé. Chaque fois qu'il passe par un point qui n'est ni le point de départ ni le point d'arrivée, il arrive par un trait et repart par un autre : les traits qui aboutissent en ce point sont donc utilisés **deux par deux**, et il y en a un nombre **pair**. Autrement dit, un point où aboutit un nombre **impair** de traits est forcément le départ ou l'arrivée. Il ne peut donc y avoir **au plus deux** tels points.

**a)** Dans le carré avec ses diagonales, chaque sommet du carré voit arriver $3$ traits (deux côtés et une diagonale) : $4$ points ont un nombre impair de traits. C'est plus de deux. **Non.**

**b)** Dans l'hexagone avec toutes ses diagonales, chaque sommet voit arriver $5$ traits (deux côtés et trois diagonales) : $6$ points ont un nombre impair de traits. **Non.**

*Remarque.* C'est la même idée que pour les sept ponts de Königsberg.
