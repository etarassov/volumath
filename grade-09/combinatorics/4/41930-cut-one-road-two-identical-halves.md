---
id: "41930"
title: "Fermer une route et couper le pays en deux moitiés identiques"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, degre, parite, lemme-des-poignees-de-main, raisonnement-par-l-absurde, disjonction-de-cas]
adapted_from: null
see_also: ["41901", "41828"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30783 ; книга Генкин С.А., Итенберг И.В., Фомин Д.В. «Ленинградские математические кружки» (1994), гл. 13 «Графы-2», задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=30783"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30783.html"
---

## Statement

Dans un pays, on peut aller de n'importe quelle ville à n'importe quelle autre par la route. De **quatre** villes partent exactement $3$ routes, et de toutes les autres villes partent exactement $4$ routes.

Montrer qu'on ne peut pas fermer une route de façon que le pays se coupe en deux régions **identiques**, c'est-à-dire telles qu'on puisse associer chaque ville de la première région à une ville de la seconde, de sorte que deux villes de la première soient reliées par une route exactement quand les deux villes associées de la seconde le sont.

## Hints

1. Si deux régions sont identiques, que peux-tu dire de leurs nombres de villes d'où partent $2$ routes, $3$ routes, $4$ routes ?
2. Dans une région, combien de villes ont un nombre impair de routes ? (Pense au lemme des poignées de main.)
3. Distingue trois cas selon les nombres de routes des deux villes que relie la route fermée : $3$ et $3$, $4$ et $4$, $3$ et $4$.
4. Dans le dernier cas, regarde la ville de la région qui avait $3$ routes.

## Solution

Supposons qu'on puisse fermer une route $uv$ de façon que le pays se coupe en deux régions identiques : $P$, qui contient $u$, et $Q$, qui contient $v$. Les deux régions étant identiques, elles ont, pour chaque nombre $d$, le **même nombre de villes d'où partent exactement $d$ routes**.

On sait aussi que dans chaque région, le nombre de villes d'où part un nombre impair de routes est **pair** (lemme des poignées de main : voir « Le nombre de mains serrées »).

Après la fermeture, seules les villes $u$ et $v$ ont perdu une route. Distinguons trois cas.

**Cas 1 : $u$ et $v$ avaient chacune $3$ routes.** Après fermeture, elles en ont $2$ : ce sont deux villes à nombre pair de routes. Les villes à nombre impair de routes sont alors les deux autres villes à $3$ routes, réparties dans $P$ et $Q$. Comme les régions sont identiques, il y en a autant dans chacune : une dans chaque région. Une seule ville à nombre impair de routes dans $P$ : c'est impossible, ce nombre doit être pair.

**Cas 2 : $u$ et $v$ avaient chacune $4$ routes.** Après fermeture, elles en ont $3$ : ce sont deux villes à nombre impair de routes, une dans chaque région. Il y a aussi les quatre villes qui avaient $3$ routes, réparties dans $P$ et $Q$ ; comme les régions sont identiques, il y a autant de villes à nombre impair de routes dans chacune : $\frac{4 + 2}{2} = 3$. Trois villes à nombre impair de routes dans $P$ : c'est impossible, ce nombre doit être pair.

**Cas 3 : $u$ avait $3$ routes et $v$ en avait $4$.** Après fermeture, $u$ a $2$ routes, $v$ en a $3$. Dans la région $P$ (qui contient $u$), il y a une ville avec exactement $2$ routes. Dans $Q$, toutes les villes ont gardé $3$ ou $4$ routes, sauf $v$ qui en a $3$ : aucune ville de $Q$ n'a exactement $2$ routes. Les deux régions ne sont donc pas identiques.

**Conclusion.** Dans les trois cas, c'est impossible.
