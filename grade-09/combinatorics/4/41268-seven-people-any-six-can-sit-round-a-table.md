---
id: "41268"
title: "Sept convives, six à la table, puis sept"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, cycle, parite, degre, demonstration]
adapted_from: null
see_also: ["42302"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 115371 ; Всероссийская олимпиада по математике, 2009-2010 (окружной этап, 9-й класс), задача 06.4.9.7 (автор: Волченков С.Г.)"
  url: "https://problems.ru/view_problem_details_new.php?id=115371"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/115371.html"
---

## Statement

Dans un groupe de sept personnes, **n'importe quelles six** peuvent s'asseoir autour d'une table ronde
de sorte que chaque personne soit entre deux personnes qu'elle connaît. (La relation « se connaître »
est symétrique.)

Montrer que les sept personnes peuvent alors toutes s'asseoir autour d'une table ronde, de la même
façon.

## Hints

1. Combien de personnes une personne $X$ connaît-elle au minimum ? Retire quelqu'un du groupe et regarde si $X$ peut encore avoir deux voisins qu'elle connaît.
2. Compte la somme, sur les sept personnes, du nombre de connaissances. Que dire du nombre de personnes qui en connaissent un nombre impair ?
3. Il y a donc une personne qui en connaît un nombre pair, et au moins trois : combien au minimum ?
4. Fais asseoir les six autres, puis cherche une place pour cette personne entre deux de ses connaissances.

## Solution

**Chacun connaît au moins trois personnes.** Soit $X$ une personne du groupe. Supposons qu'elle connaisse
au plus deux personnes. On retire du groupe une personne $Z$ choisie ainsi : un des connaissances de
$X$ s'il y en a, et n'importe qui d'autre sinon. Dans le groupe de six restant, $X$ connaît au plus
une personne ; elle ne peut donc pas avoir deux voisins qu'elle connaît. C'est contraire à l'hypothèse.
Donc chaque personne en connaît au moins $3$.

**Une personne en connaît au moins quatre.** La somme, sur les sept personnes, du nombre de personnes
qu'elles connaissent vaut le double du nombre de paires de connaissances (chaque paire est comptée deux fois :
une fois par chacune des deux personnes). Elle est donc **paire**. Si les sept personnes en connaissaient
toutes un nombre impair, la somme serait la somme de sept nombres impairs, donc impaire. Il y a donc une
personne $Y$ qui connaît un nombre **pair** de personnes, et ce nombre est au moins $3$ : il vaut au moins $4$.

**On place $Y$.** Les six autres peuvent s'asseoir autour de la table de la façon voulue, par hypothèse.
Parmi les quatre connaissances de $Y$ au moins, placées sur les six chaises, deux sont **voisines** :
sur six chaises en cercle, on ne peut pas choisir quatre chaises sans en trouver deux côte à côte
(au plus trois chaises, une sur deux, évitent d'être voisines). On glisse $Y$ entre deux voisines
$U$ et $V$ qui sont des connaissances de $Y$ : $Y$ est assise entre deux personnes qu'elle connaît, et
$U$ et $V$ ont chacune désormais $Y$ comme voisine, qu'elles connaissent. Les autres convives gardent
leurs voisins.

**Les sept personnes peuvent s'asseoir comme demandé.**
