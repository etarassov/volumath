---
id: "42027"
title: "Un gâteau pour cinq ou sept personnes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, connexite, minimum, partage, construction]
adapted_from: null
see_also: ["42026", "42028"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 104056 ; ВМШ при 57 школе, 7 класс, 2005/06, занятие 15 «Арифметические задачи», № 6 (cas particulier de la задача 98057)"
  url: "https://problems.ru/view_problem_details_new.php?id=104056"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/104056.html"
---

## Statement

Une cuisinière a préparé un gâteau et veut le couper à l'avance en morceaux (pas forcément égaux), de façon à pouvoir le partager **à parts égales** soit entre cinq personnes, soit entre sept. Un morceau n'est pas recoupé : on le donne entier à une personne.

Quel est le plus petit nombre de morceaux possible ?

## Hints

1. Imaginez le gâteau comme un long rectangle. Où faut-il couper pour pouvoir le partager en cinq parts égales ? en sept ?
2. Pour la borne inférieure, dessinez douze points : cinq pour les convives du premier cas, sept pour ceux du second. Reliez deux points quand ils reçoivent le même morceau.
3. Regardez un groupe de points reliés entre eux : combien y a-t-il de convives de chaque cas ? Comparez la quantité de gâteau.

## Solution

**Réponse : $11$ morceaux.**

*Avec $11$ morceaux, c'est possible.* Prenons le gâteau comme un rectangle de longueur $35$. Pour cinq personnes, on coupe aux positions $7, 14, 21, 28$ ; pour sept personnes, aux positions $5, 10, 15, 20, 25, 30$. Aucune position n'est commune (un multiple de $5$ et de $7$ strictement compris entre $0$ et $35$ n'existe pas). Cela fait $4 + 6 = 10$ coupes, donc $11$ morceaux. Pour cinq personnes, on regroupe les morceaux par tranches de longueur $7$ ; pour sept personnes, par tranches de longueur $5$.

*Avec moins de $11$ morceaux, c'est impossible.* Prenons une découpe qui convient aux deux cas. Dessinons $12$ points : cinq pour les convives du premier cas, sept pour ceux du second. Pour chaque morceau, on relie par un trait celui qui le reçoit dans le premier cas et celui qui le reçoit dans le second.

Prenons un groupe de points reliés entre eux (en suivant les traits) : il contient $a$ convives du premier cas et $b$ du second. Les morceaux de ce groupe sont donnés entièrement à ces convives dans chacun des deux cas, donc la quantité de gâteau qu'ils représentent vaut à la fois $\dfrac{a}{5}$ et $\dfrac{b}{7}$ du gâteau. Ainsi $7a = 5b$. Comme $a \le 5$ et $b \le 7$, la seule solution avec $a \ge 1$ est $a = 5$, $b = 7$ : le groupe contient les douze points. Le dessin est donc d'un seul morceau. Or il faut au moins $11$ traits pour relier $12$ points : on part d'un point et on ajoute les autres un par un, chacun étant atteint par un nouveau trait. Il y a donc au moins $11$ morceaux.

**Conclusion.** Le minimum est $11$ morceaux.
