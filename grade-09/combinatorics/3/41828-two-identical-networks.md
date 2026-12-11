---
id: "41828"
title: "Deux réseaux identiques ?"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, degre, connexite, contre-exemple, arbre]
adapted_from: null
see_also: ["41930"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30782 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 13, «Графы-2», задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=30782"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30782.html"
---

## Statement

On dessine des points reliés par des traits (au plus un trait entre deux points). Deux dessins sont dits **identiques** si l'on peut faire correspondre les points de l'un à ceux de l'autre, un à un, de façon que deux points soient reliés dans un dessin exactement quand leurs correspondants sont reliés dans l'autre. (Seul compte qui est relié à qui, pas la forme du dessin.)

Les deux dessins sont-ils nécessairement identiques si :

a) chacun a $10$ points, et chaque point est relié aux $9$ autres ?

b) chacun a $8$ points, et chaque point est relié à exactement $3$ autres ?

c) chacun est connexe (on peut aller de tout point à tout autre le long des traits), n'a **aucun circuit fermé** (suite de traits qui revient à son point de départ sans repasser par un même point), et a $6$ traits ?

## Hints

1. a) Que sait-on d'un point : à qui est-il relié ?
2. b) Pour construire deux dessins différents, essaie d'en faire un en deux morceaux séparés.
3. c) Un dessin connexe sans circuit fermé et à $6$ traits a $7$ points. Cherche deux dessins où l'un a un point de degré $6$.

## Solution

**a) Oui.** Dans chacun des deux dessins, chaque point est relié à tous les autres. Une correspondance quelconque entre les $10$ points des deux dessins conserve donc les liaisons : tous les couples sont reliés dans les deux.

**b) Non.** Voici deux dessins à $8$ points, chacun relié à exactement $3$ autres :

- le dessin 1 est formé de **deux groupes** de $4$ points ; dans chaque groupe, chaque point est relié aux $3$ autres, et il n'y a aucun trait entre les deux groupes ;
- le dessin 2 est le dessin des sommets et des arêtes d'un **cube**.

Dans le dessin 1, on ne peut pas aller d'un groupe à l'autre ; dans le cube, on peut aller de n'importe quel sommet à n'importe quel autre. Une correspondance qui conserverait les liaisons conserverait aussi cette propriété : les dessins ne sont donc pas identiques.

**c) Non.** Un dessin connexe sans circuit fermé et à $6$ traits a $7$ points. En voici deux :

- le dessin 1, appelé **étoile** : un point central relié aux $6$ autres, qui ne sont reliés qu'au centre ;
- le dessin 2, appelé **chemin** : $7$ points alignés, chacun relié au suivant.

Ces dessins sont connexes, sans circuit fermé, avec $6$ traits. Mais dans l'étoile un point est relié à $6$ autres, alors que dans le chemin chaque point est relié à au plus $2$ autres : les dessins ne sont pas identiques.
