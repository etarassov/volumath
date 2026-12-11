---
id: "42113"
title: "Un chemin fermé sur un Rubik's cube"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe, cube, construction, cycle, echiquier]
adapted_from: null
see_also: ["42112"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98000 ; Турнир городов, 10-й, 1988/89, весенний тур, вариант для москвичей, 7-8 класс, задача 4 (автор Фомин С.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98000"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98000.html"
---

## Statement

La surface d'un Rubik's cube ($3 \times 3 \times 3$) est formée de $54$ petits carrés, $9$ sur chacune des $6$ faces.

Peut-on dessiner sur cette surface une ligne fermée qui passe exactement une fois par chacun des $54$ petits carrés, en allant à chaque étape d'un carré à un carré voisin par un côté (jamais en passant par un sommet) ?

## Hints

1. Commencez par une seule face de $9$ carrés. Peut-on la parcourir entièrement en allant de carré voisin en carré voisin, en partant d'un coin et en finissant dans un autre coin ?
2. Pour passer d'une face à la suivante, on utilise un carré de coin : deux carrés de coin de deux faces qui se touchent au même sommet du cube ont un côté en commun.
3. Les six faces peuvent être parcourues dans l'ordre : dessus, avant, droite, dessous, arrière, gauche, puis de nouveau dessus.

## Solution

**Oui.**

**Une seule face.** Sur une face de $3 \times 3$ carrés, on peut aller d'un carré de coin à un carré de coin **voisin** en passant par les $9$ carrés, par exemple comme sur la figure (on part du coin en haut à gauche et on finit au coin en haut à droite).

![Un parcours des neuf carrés d'une face, d'un coin à un coin voisin](42113-figure-1.svg)

En tournant ou en retournant le dessin, on obtient un tel parcours entre deux coins voisins quelconques de la face (deux coins voisins sont ceux qui sont aux deux bouts d'un côté de la face).

**Enchaîner les six faces.** Nommons les sommets du cube $A, B, C, D$ pour la face avant (en bas à gauche, en bas à droite, en haut à droite, en haut à gauche) et $E, F, G, H$ pour les sommets de la face arrière situés derrière $A, B, C, D$. On parcourt les faces dans l'ordre :

| face | on entre par le coin au sommet | on sort par le coin au sommet |
|---|---|---|
| dessus | $D$ | $C$ |
| avant | $C$ | $B$ |
| droite | $B$ | $F$ |
| dessous | $F$ | $E$ |
| arrière | $E$ | $H$ |
| gauche | $H$ | $D$ |

Vérifions que cela convient.

- Dans chaque face, le coin d'entrée et le coin de sortie sont deux sommets voisins de cette face (par exemple, sur le dessus, $D$ et $C$ sont les deux bouts d'une arête). On sait donc parcourir les neuf carrés de la face de l'un à l'autre.
- La sortie d'une face et l'entrée de la suivante sont au même sommet du cube (par exemple, on sort du dessus par le carré de coin en $C$ et on entre dans l'avant par le carré de coin en $C$). Ces deux carrés se touchent par un côté. On passe donc de l'un à l'autre.
- On boucle : on sort de la face gauche en $D$ et on rentre sur le dessus en $D$.

La ligne ainsi obtenue passe une fois par chacun des $6 \times 9 = 54$ carrés et est fermée.
