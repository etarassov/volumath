---
id: "41660"
title: "Deux jetons sur l'échiquier : toutes les positions, une seule fois chacune ?"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [coloriage, parite, echiquier, denombrement, invariant, impossibilite]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98522 (пункты а) и б)) ; Турнир городов, 1999/2000 (автор Шаповалов А.В.). Le point б) est le problème 105112 de la même base, non importé séparément"
  url: "https://problems.ru/view_problem_details_new.php?id=98522"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98522.html"
---

## Statement

Sur deux cases d'un échiquier $8 \times 8$, on a posé un jeton noir et un jeton blanc (jamais sur la même case). À chaque coup, on déplace un des jetons sur une case libre voisine par un côté (en haut, en bas, à gauche ou à droite).

Une **position** est la donnée de la case du jeton noir et de la case du jeton blanc.

a) Les joueurs jouent à tour de rôle : un coup du jeton noir, puis un coup du jeton blanc, et ainsi de suite en alternant. Peut-on obtenir, en une suite de coups, toutes les positions possibles, chacune exactement une fois ?

b) Même question si on peut, à chaque coup, déplacer le jeton de son choix (sans alternance obligatoire).

## Hints

1. Combien de positions différentes y a-t-il en tout ?
2. Colorez l'échiquier comme un damier. Que devient la couleur de la case d'un jeton quand il bouge d'un cran ?
3. Distinguez les positions où les deux jetons sont sur des cases de **même couleur** et celles où ils sont sur des cases de **couleurs différentes**. Que fait un coup à ce type de position ?
4. Combien y a-t-il de positions de chaque type ? Est-ce compatible avec l'alternance ?

## Solution

Comme la question a) est un cas particulier de la question b) (une suite où les jetons alternent est une suite de coups quelconque), il suffit de montrer que b) est impossible.

Coloriage en damier : chaque coup déplace un jeton sur une case voisine, donc de couleur différente. Appelons une position **de même couleur** si les deux jetons sont sur des cases de même couleur, **de couleurs différentes** sinon. Un coup change la couleur de la case d'un seul des deux jetons : une position de même couleur devient une position de couleurs différentes, et réciproquement. Les deux types de positions **alternent** donc au long d'une suite de coups.

Si une suite de coups passait une seule fois par chacune des positions, les positions des deux types seraient en nombres égaux, ou différant de $1$ au plus.

Comptons-les.

- Jetons sur des cases de couleurs différentes : le jeton noir peut être sur n'importe laquelle des $64$ cases, le blanc sur l'une des $32$ cases de l'autre couleur : $64 \times 32 = 2\,048$ positions.
- Jetons sur des cases de même couleur : $64$ choix pour le noir, puis les $31$ autres cases de la même couleur pour le blanc (pas la même case) : $64 \times 31 = 1\,984$ positions.

Ces deux nombres diffèrent de $64$, bien plus que $1$ : impossible.

**Dans les deux cas a) et b), la réponse est non : on ne peut pas passer par toutes les positions exactement une fois.**
