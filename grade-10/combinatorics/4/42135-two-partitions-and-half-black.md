---
id: "42135"
title: "Deux découpages et la moitié de cases noires"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 45
tags: [graphe, degre, parite, chemin-eulerien, coloriage, demonstration]
adapted_from: null
see_also: ["42107"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67325 ; Московская математическая олимпиада, 87-я, 2024, 11 класс, задача 5 (авторы Грибалко А.В., Михайлов И.)"
  url: "https://problems.ru/view_problem_details_new.php?id=67325"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/67325.html"
---

## Statement

Pierre et Basile découpent chacun, indépendamment l'un de l'autre, un tableau blanc de $100 \times 100$ cases en groupes de cases. Chaque groupe est formé d'un nombre **pair** de cases (pas forcément le même pour tous les groupes), et chacun fait son propre découpage.

Est-il toujours possible de peindre en noir exactement la moitié des cases de chaque groupe de Pierre, de façon que chaque groupe de Basile contienne autant de cases noires que de cases blanches ?

## Hints

1. Essayez d'abord sur un petit tableau. Une case est dans exactement un groupe de Pierre et un groupe de Basile : regardez les cases communes à un groupe de Pierre et un groupe de Basile.
2. Dessinez un point par groupe, et reliez un groupe de Pierre à un groupe de Basile quand ils ont un nombre **impair** de cases communes. Que dire du nombre de lignes qui partent de chaque point ?
3. Sur un dessin où chaque point a un nombre pair de lignes, on peut parcourir chaque morceau en passant une fois par chaque ligne et en revenant au départ. Utilisez ces parcours pour décider quelles cases peindre.

## Solution

**Oui, c'est toujours possible.**

**Un dessin.** Traçons un point pour chaque groupe de Pierre et un point pour chaque groupe de Basile. Relions un groupe de Pierre $A$ et un groupe de Basile $B$ par une ligne quand ils ont un **nombre impair** de cases communes.

**De chaque point part un nombre pair de lignes.** Prenons un groupe de Basile $B$. Il a un nombre pair de cases, et ses cases sont réparties entre les groupes de Pierre. Si on additionne les nombres de cases communes avec chaque groupe de Pierre, on obtient un nombre pair ; il y a donc un nombre pair de termes impairs, c'est-à-dire un nombre pair de lignes qui partent de $B$. Même raisonnement pour un groupe de Pierre.

**Un parcours.** On admet le résultat suivant (voir l'exercice « Cent cercles tracés d'un seul trait ») : si dans un morceau d'un dessin chaque point a un nombre pair de lignes, on peut parcourir ce morceau en suivant chaque ligne exactement une fois et en revenant au point de départ. Orientons chaque ligne dans le sens de ce parcours (un par morceau du dessin). Alors, **en chaque point, il y a autant de lignes qui arrivent que de lignes qui partent** (chaque passage par le point utilise une ligne à l'arrivée et une ligne au départ).

**Peindre.** Pour chaque paire (groupe de Pierre $A$, groupe de Basile $B$) :

- si $A$ et $B$ ont un nombre pair de cases communes, on en peint exactement la moitié en noir ;
- si elles en ont un nombre impair, on choisit **une** case, qu'on appelle la case « spéciale » de la paire ; on partage les autres (en nombre pair) en deux moitiés, l'une noire, l'autre blanche. La case spéciale est peinte en **noir** si la ligne entre $A$ et $B$ est orientée de $A$ vers $B$, et en **blanc** si elle est orientée de $B$ vers $A$.

**Vérification.** Soit $A$ un groupe de Pierre, de $a$ cases, d'où partent $d$ lignes ($d$ est pair). Les cases de $A$ sont réparties entre ses intersections avec les groupes de Basile. Dans chaque intersection, la moitié des cases est noire, sauf pour la case spéciale quand il y en a une. Parmi les $d$ intersections impaires, il y en a $d/2$ dont la ligne part de $A$ (case spéciale noire) et $d/2$ dont la ligne arrive en $A$ (case spéciale blanche). Le nombre de cases noires est donc

$$\frac{a - d}{2} + \frac{d}{2} = \frac{a}{2}.$$

Pour un groupe de Basile $B$ de $b$ cases, avec $d'$ lignes, c'est identique : les lignes orientées de Pierre vers $B$ donnent une case spéciale noire, les autres une case blanche ; il y en a $d'/2$ de chaque sorte, et le nombre de cases noires est $\dfrac{b - d'}{2} + \dfrac{d'}{2} = \dfrac{b}{2}$.

**Chaque groupe de Pierre a exactement la moitié de cases noires, et chaque groupe de Basile a autant de cases noires que de blanches.** $\blacksquare$
