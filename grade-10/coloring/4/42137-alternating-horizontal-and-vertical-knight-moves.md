---
id: "42137"
title: "Un cavalier qui alterne coups horizontaux et verticaux"
grade: 10
theme: coloring
difficulty: 4
duration_min: 40
tags: [coloriage, echiquier, cavalier, majoration, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67489 ; Турнир городов, 46-й, 2024/25, осенний тур, сложный вариант, 8-9 класс, задача 6 (автор Грибалко А.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=67489"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/67489.html"
---

## Statement

Un coup de cavalier est dit **horizontal** s'il déplace le cavalier de deux cases horizontalement et d'une case verticalement, et **vertical** s'il le déplace d'une case horizontalement et de deux cases verticalement.

On place un cavalier sur une case d'un échiquier de $46 \times 46$ cases, et on lui fait jouer en alternance un coup horizontal, un coup vertical, un coup horizontal, etc. (le premier coup peut être de l'un ou de l'autre type). Le cavalier n'a pas le droit de passer deux fois sur la même case.

Montrer qu'il ne pourra pas jouer plus de $2024$ coups.

## Hints

1. Supposez que le premier coup soit horizontal (sinon, tournez l'échiquier). Quels sont les coups numéro $1, 3, 5, \ldots$ ?
2. Cherchez une coloration de l'échiquier telle qu'un coup horizontal change toujours la couleur de la case. Essayez des bandes verticales de largeur $2$.
3. Si le cavalier joue au moins $2025$ coups, combien de cases visite-t-il ? Groupez-les par paires.

## Solution

Quitte à tourner l'échiquier d'un quart de tour, on peut supposer que **le premier coup est horizontal**. Alors les coups numéro $1, 3, 5, \ldots$ sont horizontaux.

**Une coloration.** Découpons l'échiquier en $23$ bandes verticales de largeur $2$ colonnes, et colorions les bandes en alternance : noir, blanc, noir, blanc, …, noir (la première et la dernière bande sont noires, comme $23$ est impair). Il y a $12$ bandes noires et $11$ bandes blanches. Chaque bande a $2 \times 46 = 92$ cases : il y a donc

$$11 \times 92 = 1012 \text{ cases blanches.}$$

Un coup horizontal déplace le cavalier de deux colonnes, donc il passe d'une bande à une bande **voisine** : **un coup horizontal change toujours la couleur de la case**.

**Le raisonnement.** Supposons que le cavalier fasse au moins $2025$ coups. Il visite alors au moins $2026$ cases différentes (la case de départ comprise). Notons-les $c_0, c_1, \ldots, c_{2025}, \ldots$ dans l'ordre. Groupons les $2026$ premières par paires $(c_0, c_1)$, $(c_2, c_3)$, $\ldots$, $(c_{2024}, c_{2025})$ : cela fait $1013$ paires. Les deux cases d'une paire sont reliées par un coup d'indice impair (le coup numéro $1, 3, \ldots, 2025$), donc **horizontal** ; elles sont de couleurs différentes. Chaque paire contient donc une case blanche.

Les cases étant toutes différentes, le cavalier a visité au moins $1013$ cases blanches. Mais il n'y en a que $1012$ sur l'échiquier : contradiction.

**Le cavalier ne peut donc pas jouer plus de $2024$ coups.** $\blacksquare$
