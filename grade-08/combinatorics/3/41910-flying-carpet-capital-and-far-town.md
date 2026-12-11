---
id: "41910"
title: "Le tapis volant vers la ville Lointaine"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, degre, connexite, lemme-des-poignees-de-main, parite, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["41901", "41911", "41934"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30429 ; книга Генкин С.А., Итенберг И.В., Фомин Д.В. «Ленинградские математические кружки» (1994), гл. 6 «Графы-1», задача 16 ; задача 31072 (версия с числами 89, 1 и 20) est la même"
  url: "https://problems.ru/view_problem_details_new.php?id=30429"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30429.html"
---

## Statement

Dans le royaume de Tridevati, le seul moyen de transport est le tapis volant. De la capitale partent $21$ lignes de tapis, de la ville Lointaine une seule ligne, et de chacune des autres villes $20$ lignes. (Une ligne relie deux villes et fonctionne dans les deux sens.)

Montrer que l'on peut aller de la capitale à la ville Lointaine, éventuellement avec des correspondances.

## Hints

1. Raisonne par l'absurde : suppose qu'on ne puisse pas aller de la capitale à Lointaine. Considère toutes les villes que l'on peut atteindre depuis la capitale.
2. Peut-il partir une ligne de l'une de ces villes vers une ville que l'on ne peut pas atteindre ?
3. Additionne les nombres de lignes qui partent de chacune de ces villes. Que dire de la parité de cette somme ?

## Solution

Supposons qu'on ne puisse pas aller de la capitale à Lointaine. Notons $G$ le groupe formé de la capitale et de toutes les villes que l'on peut atteindre depuis elle ; Lointaine n'en fait pas partie.

Toute ligne qui part d'une ville de $G$ aboutit encore dans $G$ : sinon la ville d'arrivée serait atteignable depuis la capitale. Additionnons, pour toutes les villes de $G$, le nombre de lignes qui en partent. Chaque ligne de $G$ est comptée **deux fois**, une fois à chaque extrémité. La somme est donc paire.

Mais calculons cette somme directement. La capitale fournit $21$ lignes. Toute autre ville de $G$ en fournit $20$ (ce n'est pas Lointaine, puisque Lointaine n'est pas dans $G$). Si $G$ compte $k$ villes, la somme vaut
$$21 + 20(k - 1).$$
Le nombre $20(k-1)$ est pair, donc cette somme est **impaire**. C'est une contradiction.

**Conclusion.** Lointaine fait partie du groupe de villes atteignables depuis la capitale : on peut aller de la capitale à Lointaine.

## Going further

Un royaume où de la capitale partent $20$ lignes, de Lointaine une seule, et de chacune des autres villes $20$ lignes, peut-il exister ?
