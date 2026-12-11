---
id: "41603"
title: "Un plateau différent chaque jour"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, sous-ensembles, complementaire, moyenne, appariement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 34931 ; source citée : site web, sans autre précision"
  url: "https://problems.ru/view_problem_details_new.php?id=34931"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/34931.html"
---

## Statement

À la cantine, on propose six plats. Chaque jour, Hugo choisit un ensemble de plats (il peut
n'en prendre aucun, ou tous), mais il s'impose de ne **jamais** reprendre un ensemble de plats
qu'il a déjà pris un jour précédent.

1. Pendant combien de jours au maximum Hugo peut-il suivre cette règle ?
2. S'il la suit pendant ce nombre maximal de jours, combien de plats mange-t-il en moyenne
   par jour ?

## Hints

1. Pour composer un plateau, chaque plat a deux possibilités.
2. Pour la moyenne, il serait pénible de compter les plateaux de $0$, $1$, $2$, … plats.
   Associe plutôt à chaque plateau son « contraire ».
3. Le contraire d'un plateau contient exactement les plats qui n'y sont pas. Combien de plats
   un plateau et son contraire contiennent-ils à eux deux ?

## Solution

**1.** Pour composer un plateau, on décide pour chacun des six plats s'il est pris ou non :
deux possibilités par plat, et ces choix sont indépendants. Il y a donc

$$2 \times 2 \times 2 \times 2 \times 2 \times 2 = 2^6 = 64$$

plateaux différents (y compris le plateau vide). **Hugo peut suivre sa règle pendant $64$
jours au maximum**, en prenant chaque plateau une fois.

**2.** Pendant ces $64$ jours, il prend chacun des $64$ plateaux exactement une fois.

Associons à chaque plateau son **contraire** : le plateau formé des plats qui n'y sont pas. Le
contraire du contraire est le plateau de départ, et aucun plateau n'est son propre contraire.
Les $64$ plateaux se rangent donc en $32$ paires {plateau, contraire}.

Dans chaque paire, les deux plateaux contiennent à eux deux chacun des six plats une fois,
donc $6$ plats en tout. Le nombre total de plats mangés est $32 \times 6 = 192$, et la
moyenne est

$$\frac{192}{64} = 3 .$$

**Hugo mange en moyenne $3$ plats par jour.**

## Going further

Avec $n$ plats, la même idée donne $2^n$ jours et une moyenne de $\frac{n}{2}$ plats par jour.
On peut aussi le voir autrement : chaque plat est présent dans exactement la moitié des
plateaux.
