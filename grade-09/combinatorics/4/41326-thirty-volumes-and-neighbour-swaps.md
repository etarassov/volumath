---
id: "41326"
title: "Trente tomes et des échanges entre voisins"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [permutations, invariant, monovariant, echanges, paires, tri]
adapted_from: null
see_also: ["41327", "41328", "41335"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35024 ; источник не указан (web-сайт)"
  url: "https://problems.ru/view_problem_details_new.php?id=35024"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35024.html"
---

## Statement

Sur une étagère, les $30$ tomes d'une encyclopédie sont rangés dans un certain ordre. En une
opération, on peut échanger deux tomes **voisins**.

Quel est le plus petit nombre d'opérations qui permet, **quel que soit** l'ordre de départ, de
ranger les tomes dans le bon ordre (du tome $1$ au tome $30$ de gauche à droite) ?

## Hints

1. Appelle **désordre** une paire de tomes dans laquelle le tome de plus grand numéro est à
   gauche de l'autre. Combien de désordres au plus ?
2. Quand on échange deux tomes voisins, de combien le nombre de désordres peut-il changer ?
3. Pour montrer qu'on peut toujours y arriver, montre que s'il reste un désordre, il y en a un
   formé de deux tomes voisins.

## Solution

Appelons **désordre** une paire de tomes dans laquelle le tome de plus grand numéro est à gauche
de l'autre. Il y a $30 \times 29 / 2 = 435$ paires de tomes, donc au plus $435$ désordres, et le bon
ordre est le seul rangement sans aucun désordre.

**Une opération change le nombre de désordres d'exactement $1$.** Échangeons deux tomes voisins $X$
et $Y$. Pour toute paire qui contient un autre tome $Z$, la position de $Z$ par rapport à $X$ et à
$Y$ ne change pas (il était à gauche des deux ou à droite des deux, et le reste). Seule la paire
$\{X, Y\}$ change : si c'était un désordre, ce n'en est plus un, et inversement.

**Il faut parfois $435$ opérations.** Si les tomes sont au départ rangés à l'envers, de $30$ à
$1$, chacune des $435$ paires est un désordre. Chaque opération en supprime au plus un, donc il
faut au moins $435$ opérations.

**$435$ opérations suffisent toujours.** S'il reste au moins un désordre, alors il existe deux
tomes **voisins** qui forment un désordre : sinon, les numéros iraient en croissant de gauche à
droite, d'un tome à son voisin, et les tomes seraient dans le bon ordre. Échangeons ces deux
tomes : le nombre de désordres diminue de $1$. En répétant, on arrive à $0$ désordre, c'est-à-dire
au bon ordre, en autant d'opérations qu'il y avait de désordres au départ, donc au plus $435$.

**Le plus petit nombre d'opérations qui suffit toujours est $435$.**
