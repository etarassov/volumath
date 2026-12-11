---
id: "41934"
title: "La capitale ferme la moitié de ses lignes"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, degre, connexite, lemme-des-poignees-de-main, raisonnement-par-l-absurde, demonstration]
adapted_from: null
see_also: ["41901", "41910"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97779 ; Турнир городов, 3-й (1981/1982), 7-8 класс, задача 4 ; журнал «Квант», 1982, № 8, задача М756 (фольклор)"
  url: "https://problems.ru/view_problem_details_new.php?id=97779"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/97779.html"
---

## Statement

Un pays compte plus de $101$ villes. La capitale est reliée par des lignes aériennes à $100$ villes, et chacune des autres villes est reliée par des lignes aériennes à **exactement dix** villes (si $A$ est reliée à $B$, alors $B$ est reliée à $A$). On peut aller de n'importe quelle ville à n'importe quelle autre, avec correspondances.

Montrer qu'on peut supprimer la moitié des lignes qui partent de la capitale, en gardant la possibilité d'aller de n'importe quelle ville à n'importe quelle autre.

## Hints

1. Imagine que tu supprimes toutes les lignes qui partent de la capitale. En quels morceaux le reste du pays se divise-t-il ?
2. Il suffit de rétablir au moins une ligne vers chaque morceau. Combien de lignes de la capitale arrivent dans un morceau, au minimum ?
3. Pour montrer qu'un morceau ne peut pas être relié à la capitale par une seule ligne, additionne les nombres de lignes qui partent de chaque ville du morceau, en ne comptant que les lignes à l'intérieur du morceau.
4. Combien y a-t-il de morceaux au maximum ?

## Solution

Supprimons mentalement toutes les lignes qui partent de la capitale. Le reste du pays se divise en **morceaux** : des groupes de villes qu'on peut atteindre les unes depuis les autres sans passer par la capitale, deux morceaux différents n'ayant aucune ligne entre eux.

**Chaque morceau est relié à la capitale par au moins deux lignes.** Il en a au moins une, car on pouvait aller de n'importe quelle ville à la capitale. Supposons qu'un morceau $M$ ne soit relié à la capitale que par **une seule** ligne. Comptons, pour toutes les villes de $M$, le nombre de lignes qui en partent vers d'autres villes de $M$. Si $M$ compte $m$ villes :

- chaque ville de $M$ a $10$ lignes, et une seule de ces $10 m$ lignes va vers la capitale : le nombre de lignes à l'intérieur de $M$, comptées aux deux bouts, est $10 m - 1$, qui est **impair** ;
- mais chaque ligne à l'intérieur de $M$ est comptée **deux fois** (à ses deux bouts) : le total est pair.

C'est une contradiction. Chaque morceau est donc relié à la capitale par **au moins deux** lignes.

**Il y a au plus $50$ morceaux**, car les $100$ lignes de la capitale se répartissent entre les morceaux, avec au moins deux par morceau.

**On garde une ligne par morceau.** Choisissons $50$ lignes de la capitale à garder, parmi lesquelles au moins une vers chaque morceau (c'est possible car il y a au plus $50$ morceaux). Supprimons les $50$ autres. À l'intérieur d'un morceau, on peut aller de n'importe quelle ville à n'importe quelle autre ; et chaque morceau garde une ligne vers la capitale. On peut donc encore aller de n'importe quelle ville à n'importe quelle autre.

**Conclusion.** On peut supprimer $50$ des $100$ lignes de la capitale, tout en gardant le pays connexe.

## Going further

Si la capitale était reliée à $101$ villes au lieu de $100$, pourrait-on supprimer la moitié (c'est-à-dire $50$ ou $51$ lignes, selon la façon d'arrondir) de ses lignes ?
