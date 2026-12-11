---
id: "42324"
title: "Des routes principales en nombre impair"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, parite, degre, connexite, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116272 ; Турнир городов, 32-й, 2010/11, весенний тур, базовый вариант, 10-11 класс, задача 5 (Автор: Шень А.Х.)"
  url: "https://problems.ru/view_problem_details_new.php?id=116272"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/116272.html"
---

## Statement

Dans un pays, il y a $100$ villes et un certain nombre de routes ; chaque route relie deux villes, et on peut aller de n'importe quelle ville à n'importe quelle autre en suivant les routes.

Montrer qu'on peut déclarer « principales » certaines routes de façon que **de chaque ville parte un nombre impair de routes principales**.

## Hints

1. Que se passe-t-il pour une seule paire de villes, reliées par un itinéraire ? Quelles routes de l'itinéraire faut-il déclarer principales pour que les deux villes aient chacune un nombre impair de routes principales et que les villes intermédiaires en aient un nombre pair ?
2. Groupez les $100$ villes en $50$ paires et choisissez un itinéraire pour chaque paire. Que se passe-t-il pour une route empruntée par deux itinéraires ?
3. Comptez, pour une ville donnée, les passages des $50$ itinéraires par ses routes.

## Solution

Groupons les $100$ villes en $50$ paires. Pour chaque paire, choisissons un **itinéraire** qui relie les deux villes en suivant des routes et sans passer deux fois par la même ville (c'est possible : le réseau est connexe).

Pour chaque route, comptons sa **multiplicité** : le nombre d'itinéraires (parmi les $50$) qui l'empruntent. Déclarons « principales » les routes de multiplicité **impaire**.

**Vérification pour une ville $v$.** Additionnons les multiplicités de toutes les routes qui partent de $v$. Chaque itinéraire contribue à cette somme de la façon suivante :

- l'itinéraire de la paire qui contient $v$ commence ou finit en $v$ : il emprunte exactement **une** route qui part de $v$ (il ne repasse pas par $v$), il contribue donc $1$ ;
- un autre itinéraire ne passe pas par $v$ (contribution $0$) ou y passe une seule fois, en arrivant par une route et en repartant par une autre : contribution $2$.

La somme des multiplicités des routes partant de $v$ est donc égale à $1$ plus un nombre pair : **elle est impaire**. Or une somme d'entiers est impaire si et seulement si elle contient un nombre impair de termes impairs. Parmi les routes qui partent de $v$, il y a donc un nombre impair de routes de multiplicité impaire, c'est-à-dire de routes principales. $\blacksquare$
