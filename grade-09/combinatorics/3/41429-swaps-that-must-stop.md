---
id: "41429"
title: "Des échanges qui finissent par s'arrêter"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [invariant, permutations, cercle, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73649 ; «Квант», 1971, № 11, задача М114 (автор В.Б. Алексеев)"
  url: "https://problems.ru/view_problem_details_new.php?id=73649"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/73649.html"
---

## Statement

Plusieurs nombres réels sont écrits autour d'un cercle. On s'autorise l'opération suivante : si quatre nombres consécutifs $a$, $b$, $c$, $d$ (dans cet ordre autour du cercle) vérifient
$$(a - d)(b - c) < 0,$$
on peut échanger les places de $b$ et de $c$.

Montrer qu'on ne peut effectuer cette opération qu'un nombre fini de fois, quoi qu'on fasse.

## Hints

1. Cherche une quantité qui change toujours dans le même sens à chaque opération.
2. Pense à la somme $P$ des produits de deux nombres voisins sur le cercle.
3. Lors d'un échange, seuls les produits $ab$ et $cd$ sont remplacés. Par quoi ? Développe $(a - d)(b - c)$.

## Solution

Notons $P$ la somme des produits de deux nombres voisins, pour tous les couples de voisins du cercle.

**Effet d'une opération sur $P$.** Avant l'échange, on lit $\ldots, a, b, c, d, \ldots$ ; après, $\ldots, a, c, b, d, \ldots$. Les couples de voisins $(a, b)$, $(b, c)$, $(c, d)$ deviennent $(a, c)$, $(c, b)$, $(b, d)$, et tous les autres couples sont inchangés. Le produit $bc$ ne change pas. La variation de $P$ vaut donc
$$(ac + bd) - (ab + cd).$$

Or, en développant,
$$(a - d)(b - c) = ab - ac - bd + cd = (ab + cd) - (ac + bd).$$

La variation de $P$ est donc exactement $-(a - d)(b - c)$, qui est **strictement positive** puisque l'opération n'est permise que si $(a - d)(b - c) < 0$.

**Conclusion.** À chaque opération, $P$ augmente strictement. Or les nombres restent toujours les mêmes, seule leur disposition autour du cercle change ; il n'y a qu'un nombre fini de dispositions possibles, donc $P$ ne peut prendre qu'un nombre fini de valeurs. Une suite de valeurs strictement croissante prise dans un ensemble fini ne peut pas être infinie : les opérations s'arrêtent forcément.

## Going further

Une telle quantité, qui ne revient jamais en arrière, s'appelle un **semi-invariant**. C'est l'outil standard pour montrer qu'un processus s'arrête.
