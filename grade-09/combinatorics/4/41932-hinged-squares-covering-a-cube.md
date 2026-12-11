---
id: "41932"
title: "Une chaîne de cinquante-quatre carrés articulés"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, degre, parite, cube, coloriage, chemin-eulerien, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["41901", "2023"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 110023 ; Всероссийская олимпиада по математике, 1999, 4-й этап, 8 класс, задача 8 (автор Шаповалов А.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=110023"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/110023.html"
---

## Statement

Avec $54$ carrés de carton identiques de côté $1$, on a fabriqué une **chaîne ouverte** : les carrés sont articulés par leurs sommets, chaque carré (sauf les deux du bout) étant relié à ses deux voisins par deux sommets **opposés**.

Peut-on recouvrir complètement la surface d'un cube de côté $3$ avec cette chaîne ?

## Hints

1. Si c'est possible, les $54$ carrés recouvrent exactement les $54$ cases des six faces. Trace dans chaque carré une diagonale bien choisie.
2. Choisis, dans chaque carré, la diagonale qui joint les deux sommets où il est articulé. Que forment ces diagonales bout à bout ?
3. Colorie en deux couleurs les sommets du quadrillage de la surface, de façon que deux sommets voisins aient des couleurs différentes. Une diagonale relie-t-elle deux sommets de même couleur ?
4. Regarde les huit coins du grand cube. Combien de diagonales d'une même couleur y arrivent-elles ?

## Solution

**La réponse : non.**

Supposons que ce soit possible. Les $54$ carrés recouvrent alors exactement les $54$ cases des six faces du cube (chaque face est un carré $3 \times 3$, recouvert exactement par $9$ carrés de côté $1$, qui sont donc ses $9$ cases).

**Une ligne brisée de diagonales.** Dans chaque carré, traçons la diagonale qui joint ses deux sommets d'articulation (pour les deux carrés du bout, la diagonale qui part du seul sommet d'articulation). Deux carrés consécutifs de la chaîne partagent un sommet d'articulation, donc leurs diagonales se rejoignent en ce sommet : on obtient une **ligne brisée** formée de $54$ diagonales, où chaque diagonale commence là où la précédente finit.

**Deux couleurs pour les sommets.** Colorions en deux couleurs, noir et blanc, les sommets du quadrillage de la surface du cube, de façon que deux sommets voisins le long d'un côté de case aient des couleurs différentes. (On peut le faire avec les coordonnées $(x, y, z)$ des sommets, entiers de $0$ à $3$ : un sommet est noir si $x + y + z$ est pair, blanc sinon.) Une diagonale d'une case relie deux sommets qui ont la **même couleur**, puisqu'on passe de l'un à l'autre en deux pas le long de côtés.

Deux diagonales consécutives de la ligne brisée ont un sommet commun : elles ont donc la même couleur. **Toutes** les diagonales de la ligne brisée ont ainsi la même couleur, disons le noir.

**Toutes les diagonales noires y passent.** Chaque case a exactement une diagonale noire (ses quatre sommets alternent noir et blanc). La ligne brisée a une diagonale noire dans chacune des $54$ cases : elle contient donc **toutes** les diagonales noires, chacune exactement une fois.

**Le contrôle des extrémités.** Une ligne brisée qui passe par un sommet y arrive et en repart : elle utilise les diagonales qui y aboutissent deux par deux, sauf à ses deux extrémités. Au plus $2$ sommets ont donc un nombre impair de diagonales de la ligne.

Mais regardons les huit coins du grand cube : $4$ d'entre eux sont noirs. En un coin, trois faces se rencontrent, et la case de chaque face qui contient ce coin a une diagonale noire qui y aboutit. Il y a donc **exactement $3$ diagonales noires** qui aboutissent à chaque coin noir : un nombre impair, pour $4$ sommets. C'est plus que $2$ : contradiction.

**Conclusion.** Il est impossible de recouvrir le cube avec cette chaîne.

## Going further

Refais le raisonnement pour un cube de côté $2$ recouvert par une chaîne de $24$ carrés. À quel endroit cesse-t-il de montrer que c'est impossible ?
