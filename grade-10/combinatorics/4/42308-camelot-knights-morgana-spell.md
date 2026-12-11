---
id: "42308"
title: "Les chevaliers de Camelot et le sortilège de Morgane"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, principe-des-tiroirs, construction, coloriage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67456 ; Московская математическая олимпиада, 88-я, 2025, 10 класс, задача 3 (Авторы: Богданов И.И., Федотова М.)"
  url: "https://problems.ru/view_problem_details_new.php?id=67456"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/67456.html"
---

## Statement

$100$ chevaliers de la Table ronde se retrouvent à Camelot. Deux chevaliers quelconques sont soit amis, soit ennemis (l'amitié et l'inimitié sont réciproques). La fée Morgane peut choisir un chevalier et jeter un sortilège : il se fâche alors avec tous ses amis et se réconcilie avec tous ses ennemis. Elle peut jeter ce sortilège autant de fois qu'elle veut.

Montrer que Morgane peut obtenir deux groupes de $5$ chevaliers tels que chaque chevalier du premier groupe soit ennemi de chaque chevalier du second.

## Hints

1. Commencez par rendre un chevalier $K_1$ ennemi de tous les autres. Sur quels chevaliers faut-il jeter le sortilège ?
2. Choisissez ensuite un autre chevalier $K_2$ et regardez ses relations avec les $98$ chevaliers restants : lui est-il ami ou ennemi de la majorité ?
3. Recommencez en réduisant à chaque fois de moitié le groupe des chevaliers ennemis de tous les $K_i$ déjà choisis.

## Solution

Un sortilège jeté sur un chevalier ne change que les relations **de ce chevalier** avec les autres : les relations entre deux autres chevaliers ne bougent pas.

**Étape 1.** Choisissons un chevalier $K_1$. Jetons le sortilège sur chacun de ses amis : chacun devient ennemi de $K_1$. Maintenant $K_1$ est ennemi de tous les $99$ autres.

**Étape 2.** Choisissons un autre chevalier $K_2$. Parmi les $98$ chevaliers autres que $K_1$ et $K_2$, il y en a au moins $49$ qui sont ses ennemis ou au moins $49$ qui sont ses amis. Dans le second cas, on jette le sortilège sur $K_2$ : il devient ennemi de ceux-là. (Cela ne change pas ses relations avec $K_1$ ou les autres, mais seulement les siennes, et les ennemis de $K_1$ le restent.) Dans les deux cas, on obtient un groupe $T_2$ d'au moins $49$ chevaliers qui sont ennemis de $K_1$ **et** de $K_2$ ; gardons-en exactement $49$.

**Étape suivante.** On choisit un chevalier $K_3$ en dehors de $K_1$, $K_2$ et $T_2$ (c'est possible : $100 - 2 - 49 = 49$ chevaliers restent). Parmi les $49$ chevaliers de $T_2$, au moins $25$ sont ses ennemis, ou au moins $25$ sont ses amis, auquel cas on jette le sortilège sur $K_3$. On garde $25$ chevaliers qui sont ennemis de $K_1$, $K_2$ et $K_3$ : c'est le groupe $T_3$.

On recommence : $K_4$ choisi en dehors de $K_1, K_2, K_3$ et $T_3$ donne un groupe $T_4$ de $13$ chevaliers ennemis de $K_1, \ldots, K_4$ (car $\lceil 25 / 2 \rceil = 13$), puis $K_5$ choisi en dehors de $K_1, \ldots, K_4$ et $T_4$ donne un groupe $T_5$ de $7$ chevaliers ennemis de $K_1, \ldots, K_5$ (car $\lceil 13 / 2 \rceil = 7$).

À chaque étape le sortilège n'a touché que les relations du chevalier $K_i$ nouvellement choisi, jamais celles entre les chevaliers $K_j$ ($j < i$) et le groupe $T_{i-1}$ : les inimitiés déjà obtenues sont conservées.

**Conclusion.** Le premier groupe est $\{K_1, \ldots, K_5\}$ ; le second est formé de $5$ chevaliers pris dans $T_5$, qui en compte $7$. Chaque chevalier du premier groupe est ennemi de chaque chevalier du second. $\blacksquare$
