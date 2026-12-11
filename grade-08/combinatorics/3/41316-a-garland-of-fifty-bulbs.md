---
id: "41316"
title: "Une guirlande de cinquante ampoules"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [maximum, minoration, construction, regroupement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 111241 ; Окружная олимпиада (Москва), 2008, 7 класс"
  url: "https://problems.ru/view_problem_details_new.php?id=111241"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/111241.html"
---

## Statement

Une guirlande de Noël, accrochée le long du couloir du collège, est faite d'ampoules rouges et
d'ampoules bleues alignées. À côté de chaque ampoule rouge, il y a forcément au moins une
ampoule bleue.

La guirlande compte $50$ ampoules. Combien peut-elle avoir d'ampoules rouges au maximum ?

## Hints

1. Peut-il y avoir trois ampoules rouges à la suite ?
2. Découpe la guirlande en paquets de trois ampoules consécutives. Combien de bleues au moins
   dans chaque paquet ?
3. N'oublie pas les deux dernières ampoules, puis cherche une guirlande qui atteint ta borne.

## Solution

Cherchons le **plus petit** nombre d'ampoules bleues.

Trois ampoules rouges ne peuvent pas se suivre : celle du milieu aurait deux voisines rouges.
Donc, parmi trois ampoules consécutives, il y a toujours au moins une bleue.

Découpons les $48$ premières ampoules en $16$ paquets de trois ampoules consécutives. Chaque
paquet contient au moins une bleue, donc il y a au moins $16$ bleues parmi les $48$ premières.
Les ampoules $49$ et $50$ ne peuvent pas être toutes les deux rouges : l'ampoule $50$, au bout
de la guirlande, n'a qu'une voisine, la $49$. Il y a donc au moins une bleue de plus, et au
moins $17$ bleues en tout. Il y a donc au plus $50 - 17 = 33$ rouges.

Ce nombre est atteint : prenons bleues les ampoules $2, 5, 8, 11, \ldots, 47, 50$ (les numéros
qui donnent $2$ en divisant par $3$, il y en a $17$) et rouges les $33$ autres. La guirlande
commence par R B R R B R R B … R R B. Chaque rouge est voisine d'une bleue : les rouges vont par
paires, et chaque paire est encadrée de bleues, sauf la première ampoule qui touche la bleue
numéro $2$.

**La guirlande peut avoir au plus $33$ ampoules rouges.**
