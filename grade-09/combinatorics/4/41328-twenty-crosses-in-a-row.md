---
id: "41328"
title: "Vingt croix à la suite"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [echanges, majoration, construction, pire-des-cas, algorithme]
adapted_from: null
see_also: ["41326"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64833 ; Московская математическая регата, 2014/15, 9 класс, задача 9.4.3"
  url: "https://problems.ru/view_problem_details_new.php?id=64833"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/64833.html"
---

## Statement

On a écrit sur une ligne $40$ signes : $20$ croix et $20$ ronds, dans un certain ordre. En un coup,
on peut échanger deux signes voisins.

Quel est le plus petit nombre de coups qui permet, **quel que soit** l'ordre de départ, d'obtenir
$20$ croix à la suite ?

## Hints

1. Que veut dire « $20$ croix à la suite » pour les ronds ?
2. Prends le rond le plus à gauche et le rond le plus à droite. Combien de croix y a-t-il, au plus,
   du côté du bord le plus proche de l'un d'eux ?
3. Pour un mauvais cas, essaie $10$ croix, puis $20$ ronds, puis $10$ croix.

## Solution

Avoir $20$ croix à la suite, c'est avoir tous les ronds aux deux bouts de la ligne (éventuellement
tous au même bout).

**$200$ coups suffisent.** On envoie les ronds au bord un par un. Regardons le rond le plus à
gauche et le rond le plus à droite parmi ceux qui ne sont pas encore « rangés ». Il y a $20$
croix, et elles se répartissent entre la gauche du premier, la droite du second et le milieu.
Donc il y a au plus $10$ croix à gauche du premier, ou au plus $10$ croix à droite du second. On
fait glisser ce rond-là vers son bord en l'échangeant avec les croix qui le séparent du bord (ou du
dernier rond déjà rangé de ce côté) : au plus $10$ coups. On recommence avec les ronds restants.
Chaque rond demande au plus $10$ coups, et il y a $20$ ronds : au plus $20 \times 10 = 200$ coups.

**Il faut parfois $200$ coups.** Partons de $10$ croix, puis $20$ ronds, puis $10$ croix, et
numérotons les ronds de $1$ à $20$ de gauche à droite. Échanger deux ronds ne sert à rien, donc
on peut supposer qu'on ne le fait jamais : chaque coup échange un rond et une croix, et déplace
un seul rond, d'une seule case. Les ronds gardent alors leur ordre. À la fin, les ronds $1$ à $a$
sont tout à gauche et les ronds $a + 1$ à $20$ tout à droite, pour un certain $a$ entre $0$ et
$20$. Chacun des ronds $1$ à $a$ a dû passer à gauche des $10$ premières croix : il s'est déplacé
d'au moins $10$ cases. Chacun des autres a dû passer à droite des $10$ dernières croix : lui aussi
s'est déplacé d'au moins $10$ cases. Les déplacements des ronds font au total au moins
$20 \times 10 = 200$ cases, et chaque coup en fait une : il faut au moins $200$ coups.

**Le plus petit nombre de coups qui suffit toujours est $200$.**
