---
id: "42237"
title: "Une place bleue, n places vertes et des rues à sens unique"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe-oriente, connexite, raisonnement-par-l-absurde, symetrie]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73799 ; журнал Название «Квант« год Год 1974 выпуск Номер 5 Задача Номер М264"
  url: "https://problems.ru/view_problem_details_new.php?id=73799"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/73799.html"
---
## Statement

Une ville compte une place bleue et $n \ge 3$ places vertes. Chaque place verte est reliée par des rues à la place bleue et à deux autres places vertes, comme sur la figure : les places vertes forment un cercle et la place bleue est au centre. Il y a en tout $2n$ rues.

![La place bleue au centre et les places vertes autour](42237-figure-1.svg)

On met toutes les rues à sens unique, de façon que, de chaque place, on puisse partir, et que l'on puisse arriver à chaque place.

Montrer que, de chaque place, on peut aller à n'importe quelle autre en respectant les sens.

## Hints

1. Montre d'abord que, de chaque place verte, on peut aller à la place bleue.
2. Suppose que ce soit faux pour une place verte $A_1$ : dans quelle direction part-elle ? Que peut-on dire de la place où elle arrive ?
3. Pour montrer qu'on peut aller de la place bleue à chaque place verte, inverse le sens de toutes les rues.

## Solution

**Étape 1 : de chaque place verte, on peut aller à la place bleue.** Raisonnons par l'absurde : il existe une place verte $A_1$ d'où l'on ne peut pas aller à la place bleue. On peut partir de $A_1$ ; la rue empruntée ne mène pas à la place bleue (sinon on y serait), donc elle mène à une place verte voisine $A_2$. De $A_2$ on ne peut pas non plus aller à la place bleue (sinon, de $A_1$ aussi). On repart de $A_2$ : la rue ne va pas vers la place bleue, et ne revient pas à $A_1$ (les rues sont à sens unique), donc elle va vers la place verte suivante $A_3$, d'où l'on ne peut pas non plus aller à la place bleue, et ainsi de suite. On fait ainsi tout le tour du cercle et on revient à $A_1$ : toutes les rues du cercle sont orientées dans le même sens.

De plus, aucune rue ne va d'une place verte vers la place bleue (sinon, on pourrait y aller). Donc les $n$ rues qui touchent la place bleue vont toutes de la place bleue vers les places vertes : on ne peut pas arriver à la place bleue. C'est contraire à l'hypothèse.

**Étape 2 : de la place bleue, on peut aller à chaque place verte.** Inversons le sens de toutes les rues. La nouvelle circulation vérifie encore l'hypothèse (de chaque place on peut partir, et on peut arriver à chaque place). D'après l'étape 1, avec ces nouveaux sens, de chaque place verte on peut aller à la place bleue ; cela veut dire que, avec les sens d'origine, de la place bleue on peut aller à chaque place verte.

**Conclusion.** Pour aller d'une place $P$ à une place $Q$, on va de $P$ à la place bleue (étape 1 si $P$ est verte), puis de la place bleue à $Q$ (étape 2 si $Q$ est verte). Donc de chaque place on peut aller à n'importe quelle autre.
