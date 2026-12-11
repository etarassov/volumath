---
id: "41916"
title: "Les agrafes en U et l'armature du cube"
grade: 8
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, degre, denombrement, minoration, cube, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["2023"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 110222 ; Всероссийская олимпиада по математике, 2006, 4-й этап, 8 класс, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=110222"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/110222.html"
---

## Statement

Chaque pièce d'un jeu de construction « Petit soudeur » est une agrafe en forme de **U** : trois segments de longueur $1$, les deux segments des bouts étant perpendiculaires à celui du milieu et du même côté.

![Une pièce du jeu](41916-figure-1.svg)

Peut-on, avec ces pièces, souder l'armature complète d'un cube de côté $2$, découpé en $8$ petits cubes de côté $1$ ? L'armature compte $27$ points reliés par des segments de longueur $1$ : deux points voisins sont reliés par **exactement un** segment de fil.

## Hints

1. Combien y a-t-il de segments dans l'armature ? Combien de pièces faut-il alors ?
2. Regarde un coin du grand cube : trois segments s'y rejoignent. Combien de segments une même pièce peut-elle apporter en ce point ?
3. Regarde le centre du grand cube : combien de segments s'y rejoignent ? Combien de pièces au moins ?
4. Une même pièce peut-elle servir à deux endroits « spéciaux » (deux coins, ou un coin et le centre) ? Compare les distances entre les points d'une pièce et les distances entre les points spéciaux.

## Solution

**Non, c'est impossible.**

**Le nombre de pièces.** L'armature a $54$ segments : dans chacune des trois directions, il y a $3 \times 3 = 9$ lignes de $2$ segments, soit $3 \times 9 \times 2 = 54$. Chaque pièce apporte $3$ segments et deux pièces ne peuvent pas se recouvrir, donc il faut exactement $54 \div 3 = 18$ pièces.

**Un point où l'on soude plusieurs segments.** Aux huit coins du grand cube, trois segments se rejoignent. Au centre, six segments se rejoignent. Une pièce ne peut pas fournir plus de $2$ segments en un même point : seuls les deux coudes du U ont deux segments, les deux bouts n'en ont qu'un.

- Pour chacun des $8$ coins, il faut donc **au moins deux** pièces.
- Pour le centre, il faut **au moins trois** pièces.

**Une pièce ne sert pas à deux de ces points.** Deux points quelconques d'une même pièce sont à une distance d'au plus $\sqrt{2}$ : par exemple, un bout et le coude opposé sont à distance $\sqrt{2}$, un bout et l'autre bout à distance $1$. Or deux coins du grand cube sont à distance au moins $2$, et le centre est à la distance $\sqrt{3}$ de chaque coin. Ces distances sont toutes plus grandes que $\sqrt{2}$. Aucune pièce ne touche donc deux de ces $9$ points.

**Conclusion.** Il faut au moins $8 \times 2 + 3 = 19$ pièces, toutes différentes. Or l'armature n'en demande que $18$. C'est impossible.

## Going further

Et pour l'armature d'un cube de côté $1$ (douze segments) : peut-on la souder avec ces pièces ? Avec combien de pièces ?
