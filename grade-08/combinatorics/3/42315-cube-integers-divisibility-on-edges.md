---
id: "42315"
title: "Un cube dont les sommets portent des entiers"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [construction, divisibilite, nombres-premiers, graphe, cube]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98470 ; Турнир городов, 21-й, 1999/2000, весенний тур, тренировочный вариант, 8-9 класс, задача 4 (Автор: Шаповалов А.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98470"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98470.html"
---

## Statement

Peut-on écrire un entier naturel à chaque sommet d'un cube de sorte que, pour deux sommets reliés par une arête, l'un des deux nombres divise l'autre, alors que, pour deux sommets qui ne sont **pas** reliés par une arête, aucun des deux nombres ne divise l'autre ?

## Hints

1. Pouvez-vous choisir quatre sommets du cube dont deux quelconques ne sont pas reliés ? Quels nombres leur donner pour qu'ils ne se divisent pas les uns les autres ?
2. Pour un des quatre sommets restants, combien de voisins a-t-il parmi les quatre premiers ? Quel nombre peut-on lui donner ?

## Solution

**Oui.** Colorions les sommets du cube en noir et blanc comme un damier : deux sommets reliés par une arête sont de couleurs différentes. Il y a quatre sommets noirs, et deux d'entre eux ne sont jamais reliés. On place sur ces quatre sommets les quatre nombres premiers $2$, $3$, $5$, $7$.

Un sommet blanc est relié à exactement trois sommets noirs. On lui donne le **produit** des trois nombres premiers de ses voisins noirs. Les quatre sommets blancs reçoivent ainsi $3 \times 5 \times 7 = 105$, $2 \times 5 \times 7 = 70$, $2 \times 3 \times 7 = 42$ et $2 \times 3 \times 5 = 30$, chacun étant le produit de trois des quatre nombres premiers (chaque sommet blanc manque un sommet noir différent).

Vérifions :

- **Deux sommets reliés par une arête** : un sommet noir et un sommet blanc voisin. Le nombre premier du sommet noir divise le produit du sommet blanc.
- **Deux sommets noirs** : deux nombres premiers distincts, aucun ne divise l'autre.
- **Deux sommets blancs** : chacun est un produit de trois nombres premiers parmi quatre, et le produit manquant n'est pas le même : aucun ne divise l'autre.
- **Un sommet noir (nombre premier $p$) et un sommet blanc non reliés** : $p$ ne figure pas parmi les trois facteurs du nombre du sommet blanc, donc $p$ ne le divise pas ; et ce nombre, au moins égal à $30$, est plus grand que $p$, donc il ne divise pas $p$ non plus.

Les conditions sont donc toutes remplies.
