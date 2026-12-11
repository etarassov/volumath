---
id: "41772"
title: "Trente et une cases noires sans côté commun"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [denombrement, echiquier, quadrillage, disjonction-de-cas, decoupage-en-blocs]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98498 ; Турнир городов, XXII турнир (2000/2001), осенний тур, основной вариант, 8-9 класс, задача 4 (автор Р. Г. Женодаров)"
  url: "https://problems.ru/view_problem_details_new.php?id=98498"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98498.html"
---

## Statement

On colorie les cases d'un échiquier $8 \times 8$ en noir ou en blanc de façon qu'il y ait exactement $31$ cases noires et que **deux cases noires n'aient jamais un côté commun**.

De combien de façons peut-on le faire ? (Deux colorations sont différentes si une case est noire dans l'une et blanche dans l'autre.)

## Hints

1. Découpez l'échiquier en $16$ carrés de $2 \times 2$. Combien de cases noires un tel carré peut-il contenir au plus ?
2. Il y a $31$ cases noires pour $16$ carrés. Combien de carrés contiennent $2$ cases noires, combien en contiennent $1$ ?
3. Dans un carré qui contient $2$ cases noires, comment sont-elles placées ? Qu'en déduit-on pour le carré voisin ?

## Solution

Découpons l'échiquier en $16$ carrés de $2 \times 2$. Dans un tel carré, deux cases noires ne peuvent pas être voisines, donc il y en a au plus $2$, et s'il y en a $2$, elles sont **en diagonale**.

Avec $31 = 16 \times 2 - 1$ cases noires, un seul carré (appelons-le **le carré spécial**) contient $1$ case noire, et les $15$ autres en contiennent exactement $2$, placées en diagonale.

**La coloration des $15$ carrés ordinaires.** Prenons deux carrés ordinaires qui se touchent par un côté, par exemple l'un à côté de l'autre. Si le premier a ses cases noires en position « $\searrow$ » (haut gauche et bas droite), la case du carré de droite qui touche la case noire en bas à droite ne peut pas être noire : le carré de droite a donc sa diagonale noire en « $\searrow$ » aussi. Ainsi, deux carrés ordinaires voisins ont la même diagonale. Comme les $15$ carrés ordinaires restent liés entre eux par des côtés (un carré enlevé d'une grille $4 \times 4$ ne la déconnecte pas), tous ont la même orientation : leurs cases noires sont toutes les cases d'une même couleur de l'échiquier « classique » (celle de la case en haut à gauche, ou l'autre couleur). Il y a donc **deux** possibilités pour cette partie, symétriques l'une de l'autre.

**Le carré spécial.** Fixons l'une des deux colorations et regardons les cases noires de l'échiquier classique : appelons « cases du motif » les $32$ cases de même couleur que la case en haut à gauche, par exemple. Le carré spécial contient deux cases du motif, en diagonale, et deux autres cases. On doit y mettre **une** case noire qui n'est voisine d'aucune case noire.

- Une case du motif a ses voisines hors du motif, qui sont blanches : on peut la rendre noire. Cela donne $2$ possibilités.
- Une case hors du motif a ses voisines dans le motif. Ses voisines **à l'intérieur** du carré spécial sont blanches, mais ses voisines **à l'extérieur** du carré spécial sont noires. Elle ne convient donc que si elle n'a aucune voisine hors du carré spécial, c'est-à-dire si c'est un coin de l'échiquier. Parmi les quatre coins de l'échiquier, deux sont dans le motif, et deux n'y sont pas (les coins en haut à droite et en bas à gauche, ou l'inverse). Un carré spécial placé dans un coin dont la case de coin est hors du motif a donc une possibilité de plus.

Il y a ainsi, pour un motif donné, $2$ possibilités pour chacun des $14$ carrés spéciaux qui n'ont pas cette particularité, et $3$ possibilités pour chacun des $2$ carrés de coin concernés. Cela fait $14 \times 2 + 2 \times 3 = 34$ colorations par motif.

Avec les deux motifs, le total est $2 \times 34 = 68$.

**Réponse : $68$ colorations.**
