---
id: "41431"
title: "Cent tickets qui changent d'un chiffre à la fois"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [permutations, parite, chiffres, construction, majoration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98612 ; Турнир городов, 24-й турнир (2002/03), весенний тур, тренировочный вариант, 10-11 класс, задача 4 (автор А.В. Шаповалов)"
  url: "https://problems.ru/view_problem_details_new.php?id=98612"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98612.html"
---

## Statement

Cent tickets portant les numéros $00, 01, 02, \ldots, 99$ sont posés en ligne, dans l'ordre croissant. On les réordonne ensuite de façon que chaque ticket s'obtienne à partir du précédent en augmentant ou en diminuant de $1$ **un seul** de ses deux chiffres. Par exemple, après $29$ peuvent venir $19$, $39$ ou $28$, mais pas $30$ ni $20$.

Au plus combien de tickets peuvent être restés à leur place ?

## Hints

1. Regarde la parité de la somme des deux chiffres d'un ticket. Que devient-elle d'un ticket au suivant dans le nouvel ordre ?
2. Compare la parité de la somme des chiffres d'un ticket et la parité de sa place. Dans le nouvel ordre, cette comparaison donne-t-elle toujours le même résultat ?
3. Dans l'ordre de départ, pour combien de tickets la somme des chiffres a-t-elle la même parité que la place ?

## Solution

Numérotons les places de $0$ à $99$ : dans l'ordre de départ, le ticket $\overline{xy}$ est à la place $10x + y$.

**Majoration.** Dans le nouvel ordre, deux tickets voisins ont des sommes de chiffres qui diffèrent de $1$ : la parité de la somme des chiffres change à chaque pas. La parité de la place change aussi à chaque pas. Donc l'une des deux situations suivantes a lieu pour **tous** les tickets du nouvel ordre à la fois :

- soit chaque ticket a une somme de chiffres de même parité que sa place ;
- soit chaque ticket a une somme de chiffres de parité différente de sa place.

Dans l'ordre de départ, le ticket $\overline{xy}$ est à la place $10x + y$, qui a la même parité que $y$, tandis que sa somme de chiffres est $x + y$. Les deux parités coïncident exactement quand $x$ est pair, c'est-à-dire pour les $50$ tickets des dizaines $0, 2, 4, 6, 8$ ; elles diffèrent pour les $50$ autres.

Dans le premier cas, les $50$ tickets à dizaine impaire ne peuvent pas être à leur place d'origine (la parité ne correspond pas) ; dans le second cas, ce sont les $50$ tickets à dizaine paire. Dans tous les cas, au moins $50$ tickets ont bougé : **au plus $50$ restent en place.**

**Exemple avec $50$ tickets en place.** On garde les dizaines paires dans l'ordre croissant et on renverse les dizaines impaires :
$$00, 01, \ldots, 09, \ 19, 18, \ldots, 10, \ 20, 21, \ldots, 29, \ 39, 38, \ldots, 30, \ \ldots, \ 99, 98, \ldots, 90.$$
Chaque pas change un seul chiffre de $1$ (par exemple $09 \to 19$, $10 \to 20$, $29 \to 39$). Les $50$ tickets des dizaines paires sont à leur place.

**Réponse : $50$ tickets au plus.**
