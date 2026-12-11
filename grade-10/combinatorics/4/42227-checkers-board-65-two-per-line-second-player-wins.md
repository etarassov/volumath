---
id: "42227"
title: "Des pions sur l'échiquier 65 × 65 : au plus deux par ligne"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [jeu, strategie-gagnante, graphe, reformulation, parite]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 105123 ; олимпиада Название Московская математическая олимпиада год Номер 65 Год 2002 вариант Класс 8 задача Номер 4"
  url: "https://problems.ru/view_problem_details_new.php?id=105123"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/105123.html"
---
## Statement

Deux joueurs placent à tour de rôle un pion sur une case libre d'un échiquier de $65 \times 65$ cases. Aucune ligne (rangée horizontale ou verticale) ne doit contenir plus de **deux** pions. Celui qui ne peut plus jouer perd.

Qui gagne avec un jeu parfait : le premier ou le second joueur ?

## Hints

1. Essaie d'abord avec un échiquier $3 \times 3$ : joue quelques parties.
2. Traduis le jeu en dessin : deux rangées de $65$ points, l'une pour les $65$ lignes horizontales, l'autre pour les $65$ colonnes. Poser un pion sur une case revient à tracer un segment entre le point de sa ligne et celui de sa colonne. Quelle règle porte alors sur les points ?
3. La règle dit qu'un point ne peut être l'extrémité de plus de deux segments. Le second joueur cherche à maintenir une unique ligne brisée « ouverte » qu'il allonge à chaque coup.
4. Pense aussi à la manière de terminer : dans quel cas le second joueur peut-il refermer la ligne brisée ?

## Solution

**Un autre regard sur le jeu.** Dessinons deux rangées de $65$ points : les points de la rangée du haut représentent les $65$ lignes horizontales de l'échiquier, ceux de la rangée du bas les $65$ colonnes. Poser un pion à l'intersection d'une ligne et d'une colonne revient à tracer un segment entre le point de cette ligne et le point de cette colonne. La règle du jeu devient : **de chaque point partent au plus deux segments**. Un point où partent deux segments est « complet ». Perd celui qui ne peut tracer aucun nouveau segment.

**La réponse : le second joueur gagne.** Il se donne comme objectif que, après chacun de ses coups, tous les segments déjà tracés forment **une seule ligne brisée ouverte** (un chemin sans bout commun avec lui-même). Il suffit de montrer qu'il peut le faire à chaque tour. Appelons $k$ le nombre de coups déjà joués par le second joueur ; la ligne brisée est alors faite de $2k$ segments et passe par $2k + 1$ points, dont $k + 1$ points d'une rangée et $k$ de l'autre, de sorte que ses **deux extrémités sont dans la même rangée** (la rangée qui compte $k + 1$ points). Les points intérieurs de la ligne brisée sont complets.

*Premier coup.* Le premier joueur trace un segment. Le second prolonge ce segment, d'un côté, jusqu'à un point libre de l'autre rangée : on a une ligne brisée de $2$ segments dont les extrémités sont dans la même rangée.

*Un coup du premier joueur quand $k \ge 1$.* Les extrémités de la ligne brisée sont les seuls points de la ligne qui ne sont pas complets, et elles sont dans la même rangée ; un segment ne peut pas les joindre (il relie toujours un point de chaque rangée). Le premier joueur a donc deux sortes de coups.

- Il prolonge la ligne brisée, en reliant l'une de ses extrémités à un point libre de l'autre rangée. La ligne a alors $2k + 1$ segments, et ses extrémités sont dans deux rangées différentes. Le second joueur la prolonge à l'autre bout (le point qui vient d'être ajouté) vers un point libre de l'autre rangée, ce qui la ramène à $2k + 2$ segments et deux extrémités dans la même rangée.
- Il trace un segment à part, entre deux points libres. Le second joueur relie alors une extrémité de la ligne brisée au point de ce segment situé dans l'autre rangée ; il en résulte une seule ligne brisée de $2k + 2$ segments.

*Le second joueur trouve-t-il toujours un point libre ?* Après le coup du premier joueur, la ligne brisée a $2k + 1$ segments, donc $k + 1$ points dans chaque rangée. Tant que $k + 1 < 65$, c'est-à-dire pour $k \le 63$, il reste un point libre dans chaque rangée. La première possibilité exige un point libre de l'autre rangée, qui existe.

*Le dernier tour.* Après le $64^{\text{e}}$ coup du second joueur ($k = 64$), la ligne brisée a $128$ segments, $65$ points dans la rangée qui contient les extrémités et $64$ dans l'autre. Il reste exactement un point libre $L$, dans l'autre rangée. Tous les points de la première rangée sont dans la ligne brisée, et seuls ses deux extrémités ne sont pas complets. Le premier joueur n'a donc qu'un seul coup possible : relier une extrémité à $L$. Le second relie alors l'autre extrémité à $L$ : la ligne brisée est refermée et passe par les $130$ points, qui sont tous complets. Le premier joueur ne peut plus jouer et perd.

**Conclusion.** Le second joueur gagne.
