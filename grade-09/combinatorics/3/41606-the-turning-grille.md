---
id: "41606"
title: "La grille tournante"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, principe-multiplicatif, rotation, cryptographie]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35667 ; site « Криптография » (cryptography.ru)"
  url: "https://problems.ru/view_problem_details_new.php?id=35667"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35667.html"
---

## Statement

Pour chiffrer un message, on utilise une **grille tournante** : un carré de papier quadrillé
de $n \times n$ cases, avec $n$ pair, dans lequel on a découpé certaines cases. Un des côtés de
la grille est marqué.

On pose la grille sur une feuille blanche de la même taille, côté marqué en haut, et on écrit
les premières lettres du message dans les trous, une par trou. Puis on tourne la grille d'un
quart de tour autour du centre et on continue d'écrire dans les trous, et ainsi de suite pour
les quatre positions (côté marqué en haut, à droite, en bas, à gauche).

Une grille est une **clé** si, au cours des quatre positions, chaque case de la feuille se
trouve sous un trou **exactement une fois** : on remplit alors la feuille avec un message de
$n^2$ lettres.

Combien y a-t-il de clés différentes ?

## Hints

1. Prends une case de la feuille. En tournant le carré d'un quart de tour, puis d'un autre, et
   encore d'un autre, par quelles cases passe-t-elle ?
2. Les cases se regroupent par quatre. Combien de groupes y a-t-il ?
3. Dans chaque groupe, combien de cases faut-il découper dans la grille ?

## Solution

Faire tourner une case du carré d'un quart de tour autour du centre, puis encore d'un quart de
tour, et encore une fois, la fait passer par quatre cases. Comme $n$ est pair, le centre du
carré n'est pas une case, et ces quatre cases sont toujours différentes. Les $n^2$ cases se
répartissent donc en $\frac{n^2}{4}$ **groupes de quatre** cases qui s'échangent par les
quarts de tour.

Prenons un trou de la grille, à la place $c$. Au cours des quatre positions, ce trou se pose
successivement sur les quatre cases du groupe de $c$, une fois chacune. Donc :

- si la grille a deux trous dans un même groupe, chaque case de ce groupe est couverte deux
  fois ;
- si la grille n'a aucun trou dans un groupe, les cases de ce groupe ne sont jamais couvertes.

Une grille est donc une clé exactement quand elle a **un trou et un seul dans chaque groupe**.
Et réciproquement, une telle grille couvre bien chaque case une fois.

Pour fabriquer une clé, on choisit dans chacun des $\frac{n^2}{4}$ groupes la case à découper :
$4$ choix par groupe, indépendants les uns des autres. Le nombre de clés est

$$4^{n^2/4} .$$

**Il y a $4^{n^2/4}$ clés**, c'est-à-dire $2^{n^2/2}$. Par exemple $4^4 = 256$ clés pour une
grille $4 \times 4$ et $4^{16}$, plus de quatre milliards, pour une grille $8 \times 8$.

## Going further

Que se passe-t-il si $n$ est impair ? Que faut-il faire de la case centrale ?
