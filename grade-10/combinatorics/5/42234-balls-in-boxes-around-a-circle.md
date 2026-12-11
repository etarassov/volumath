---
id: "42234"
title: "Des billes dans des boîtes autour d'un cercle"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 45
tags: [graphe-oriente, invariant, recurrence, graphe-des-positions]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 105119 ; олимпиада Название Московская математическая олимпиада год Номер 64 Год 2001 вариант Класс 11 задача Номер 6 ; олимпиада Название Турнир городов Турнир Дата 2000/2001 Номер 22 вариант Вариант весенний тур, основной вариант, 10-11 класс Задача Номер 7"
  url: "https://problems.ru/view_problem_details_new.php?id=105119"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/105119.html"
---
## Statement

Plusieurs boîtes sont disposées autour d'un cercle. Chacune contient un nombre quelconque de billes (éventuellement aucune). Un **coup** consiste à prendre toutes les billes d'une boîte et à les répartir, en tournant dans le sens des aiguilles d'une montre à partir de la boîte suivante, à raison d'une bille par boîte.

a) On choisit une boîte non vide pour le premier coup. À chaque coup suivant, on prend les billes dans la boîte où est tombée la **dernière** bille du coup précédent. Montrer qu'à un moment la situation de départ (le même nombre de billes dans chaque boîte) se reproduit.

b) Montrer que, de n'importe quelle répartition des billes dans les boîtes, on peut passer en quelques coups à n'importe quelle autre répartition (avec le même nombre total de billes).

## Hints

1. a) Appelle « état » la donnée de la répartition **et** de la boîte où l'on doit prendre les billes au prochain coup. Le nombre d'états est fini. Montre que, d'un état, on peut retrouver l'état précédent.
2. a) Pour retrouver l'état précédent : la boîte marquée vient de recevoir la dernière bille. Remonte en retirant une bille par boîte en reculant, jusqu'à rencontrer une boîte vide.
3. b) Si un coup mène de $A$ à $B$, d'après a) on peut revenir de $B$ à $A$. Il suffit alors de savoir aller de n'importe quelle répartition à une répartition fixée où toutes les billes sont dans une même boîte.
4. b) Pour rassembler les billes dans la boîte $m$ : prends toujours les billes dans la boîte non vide la plus proche de $m$ avant $m$.

## Solution

**a)** Un *état* est une répartition des billes, accompagnée de la boîte marquée où l'on doit prendre les billes au prochain coup. Il y a un nombre fini d'états. À partir d'un état, le coup suivant est déterminé ; il mène à un nouvel état, dont la boîte marquée est celle où est tombée la dernière bille (elle contient au moins une bille, donc on peut toujours jouer).

*On peut retrouver l'état précédent.* Supposons qu'on connaisse l'état obtenu après un coup, avec sa boîte marquée $m$. Le dernier coup a pris toutes les billes d'une boîte $b$ et les a distribuées dans $b+1, b+2, \ldots$ jusqu'à $m$. Pour défaire ce coup, on retire une bille de $m$, puis de la boîte précédente (en reculant, dans le sens inverse des aiguilles d'une montre), puis de la précédente, et ainsi de suite, en continuant à tourner, jusqu'à ce qu'on arrive à une boîte vide : c'est la boîte $b$ de départ du coup (elle était vide juste après le coup, puisqu'on venait de la vider ; les billes qu'elle a pu recevoir ensuite, en cas de tour complet, sont retirées aussi). On y dépose toutes les billes retirées, et on la marque. Ainsi, deux états différents ne peuvent pas mener au même état : le passage à l'état suivant est une correspondance « un pour un » entre un ensemble fini et lui-même.

*Conclusion de a).* Partons d'un état $E_1$ et suivons les coups : $E_1, E_2, E_3, \ldots$. Il n'y a qu'un nombre fini d'états, donc deux d'entre eux sont égaux, $E_p = E_q$ avec $p < q$. Comme l'état précédent est déterminé de façon unique, on en déduit $E_{p-1} = E_{q-1}$, puis de proche en proche $E_1 = E_{q-p+1}$. La situation de départ revient donc.

**b)** *On peut toujours revenir en arrière.* Si un coup mène d'une répartition $A$ à une répartition $B$, alors en reprenant ces billes selon la règle de a) à partir de l'état obtenu en $B$, on repasse par la répartition $A$ (d'après a), l'état de départ $A$ revient). Donc si l'on peut aller de $A$ à $C$ en plusieurs coups, on peut aussi aller de $C$ à $A$ (en défaisant les coups l'un après l'autre).

*Un état de référence.* Choisissons une boîte $m$ et appelons $M$ la répartition où toutes les billes sont dans $m$. On montre qu'on peut aller de n'importe quelle répartition à $M$. À chaque coup, on prend les billes de la boîte non vide qui précède le plus près $m$ (en reculant à partir de $m$). Les boîtes entre elle et $m$ sont vides. Ou bien les billes arrivent jusqu'à $m$, et le nombre de billes dans $m$ augmente ; ou bien elles s'arrêtent avant, et la boîte non vide la plus proche de $m$ est alors plus proche qu'avant. Dans les deux cas, on progresse ; au bout d'un nombre fini de coups, toutes les billes sont dans $m$.

*Conclusion de b).* Pour aller de $A$ à $B$, on va de $A$ à $M$, puis de $B$ à $M$ en sens inverse : comme les coups se défont, on peut aller de $M$ à $B$. Donc on passe de $A$ à $B$.
