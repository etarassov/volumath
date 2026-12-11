---
id: "42139"
title: "Découper un damier 9 × 9 le long des diagonales"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 45
tags: [graphe, arbre, formule-euler, majoration, construction, quadrillage]
adapted_from: null
see_also: ["42117"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98618 ; Турнир городов, 24-й, 2002/03, весенний тур, основной вариант, 8-9 класс, задача 5 (автор Акулич И.Ф.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98618"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98618.html"
---

## Statement

Sur un damier de $9 \times 9$ cases, on **découpe** certaines cases le long de leurs **deux diagonales** (une case découpée est ainsi coupée en quatre triangles).

Quel est le plus grand nombre de cases que l'on peut découper ainsi sans que le damier se sépare en plusieurs morceaux ?

## Hints

1. Peut-on découper une case du bord ? Dessinez les diagonales d'une case du bord : que se passe-t-il pour les morceaux ?
2. Dessinez un point à chaque sommet de case et au centre de chaque case découpée, et une ligne pour chaque moitié de diagonale. Le damier reste d'un seul morceau si et seulement si ce dessin ne contient aucune boucle.
3. Pour un dessin sans boucle fait de $c$ morceaux, combien y a-t-il de points de plus que de lignes ?

## Solution

**On ne peut pas découper les cases du bord.** Si l'on découpe une case du bord, ses deux diagonales forment une croix qui touche le bord du damier en au moins deux points (une case du bord a au moins deux sommets sur le bord) : un petit triangle de cette case est alors détaché du reste du damier.

Seules les $7 \times 7$ cases intérieures peuvent donc être découpées, et leurs sommets sont parmi les $8 \times 8 = 64$ points du quadrillage qui ne sont pas sur le bord du damier.

**Un majorant.** Supposons que l'on découpe $k$ cases sans que le damier se sépare. Considérons le dessin fait de tous les sommets des cases découpées, des centres de ces cases, et des **moitiés de diagonales** (quatre par case découpée).

- Il a au plus $64 + k$ points (au plus $64$ sommets, plus $k$ centres) et exactement $4k$ lignes.
- Il ne contient **aucune boucle** : une boucle fermée dans le dessin séparerait du reste du damier les cases qu'elle entoure.

On admet que, dans un dessin sans boucle fait de $c$ morceaux, le nombre de points est égal au nombre de lignes plus $c$ (chaque morceau est un arbre : un point de plus que de lignes, voir l'exercice « Un arbre : n points, n − 1 segments »). On a donc

$$64 + k \geqslant (\text{nombre de points}) = 4k + c \geqslant 4k + 1, \qquad \text{donc} \qquad 3k \leqslant 63, \qquad k \leqslant 21 .$$

**Un exemple avec $21$ cases.** Numérotons les cases intérieures par $(i, j)$ avec $1 \leqslant i, j \leqslant 7$, la case $(i, j)$ ayant pour sommets les points $(i, j)$, $(i + 1, j)$, $(i, j + 1)$ et $(i + 1, j + 1)$ du quadrillage. On découpe les $21$ cases marquées de la figure : les $16$ cases $(i, j)$ avec $i$ et $j$ impairs, plus les cinq cases $(2, 2)$, $(2, 6)$, $(4, 4)$, $(6, 2)$ et $(6, 6)$.

![Les 21 cases découpées sur le damier de 9 × 9](42139-figure-1.svg)

Vérifions que le damier reste d'un seul morceau.

- Les $16$ cases $(i, j)$ avec $i$ et $j$ impairs n'ont aucun sommet commun deux à deux ; elles sont regroupées par quatre autour de chacune des cases $(2, 2)$, $(2, 6)$, $(6, 2)$ et $(6, 6)$. Par exemple, $(2, 2)$ partage un sommet avec chacune des cases $(1, 1)$, $(3, 1)$, $(1, 3)$ et $(3, 3)$.
- La case $(4, 4)$ partage un sommet avec chacune des cases $(3, 3)$, $(5, 3)$, $(3, 5)$ et $(5, 5)$, qui appartiennent aux quatre groupes. Le dessin est donc d'un seul morceau.
- Les $21$ cases ont à elles toutes $64$ sommets différents (chaque point intérieur du quadrillage est sommet d'une case découpée). Le dessin a donc $64 + 21 = 85$ points et $4 \times 21 = 84$ lignes, et il est d'un seul morceau : c'est un arbre, il n'a aucune boucle.

Le damier reste donc d'un seul morceau.

**Le plus grand nombre de cases est $21$.**
