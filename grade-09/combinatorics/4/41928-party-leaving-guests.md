---
id: "41928"
title: "Les invités qui partent un par un"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, degre, maximum, algorithme, principe-extremal, construction]
adapted_from: null
see_also: ["41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 110136 ; Всероссийская олимпиада по математике, 2003, 4-й этап, 9 класс (задача 03.4.9.6) et 11 класс (задача 03.4.11.6) (автор Берлов С.Л.)"
  url: "https://problems.ru/view_problem_details_new.php?id=110136"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/110136.html"
---

## Statement

Cent personnes viennent à une soirée. Chacune connaît certaines autres (la connaissance est réciproque). Puis, par étapes numérotées $0, 1, 2, \ldots, 99$ :

- à l'étape $0$, partent ceux qui ne connaissent aucune des personnes présentes ;
- à l'étape $1$, partent ceux qui connaissent exactement une des personnes encore présentes ;
- à l'étape $2$, partent ceux qui connaissent exactement deux des personnes encore présentes, et ainsi de suite jusqu'à l'étape $99$.

À chaque étape, toutes les personnes concernées partent en même temps. Quel est le plus grand nombre de personnes qui ont pu rester à la fin ?

## Hints

1. Essaie un petit cas : $5$ personnes qui se connaissent toutes sauf deux. Que se passe-t-il ?
2. Pourquoi, au début, personne ne part-il avant l'étape $k$, si $k$ est le plus petit nombre de connaissances que quelqu'un a ?
3. Pour montrer que $99$ ou $100$ est impossible, suppose qu'au plus une personne soit partie. Qui part, et à quelle étape ?
4. Après son départ, que doit-il se passer pour tous les autres, jusqu'à l'étape $99$ ?

## Solution

**La réponse : $98$ personnes.**

**Un exemple avec $98$ personnes restantes.** Supposons que les $100$ personnes se connaissent toutes, sauf deux d'entre elles, $A$ et $B$, qui ne se connaissent pas. Alors $A$ et $B$ connaissent $98$ personnes, et chacune des $98$ autres connaît $99$ personnes. Aux étapes $0$ à $97$, personne n'a exactement ce nombre de connaissances : personne ne part. À l'étape $98$, $A$ et $B$ ont exactement $98$ connaissances : ils partent. Les $98$ personnes restantes se connaissent toutes entre elles : chacune a $97$ connaissances. À l'étape $99$ (et il n'y en a pas d'autre), personne n'a $99$ connaissances. Il reste $98$ personnes.

**Il ne peut pas rester $99$ ou $100$ personnes.** Supposons qu'au plus une personne soit partie au cours de la soirée.

Soit $k$ le plus petit nombre de connaissances d'une personne au début, et soit $A$ une personne qui a $k$ connaissances. Avant l'étape $k$, personne ne part : tant que personne n'est parti, chacun garde au moins $k$ connaissances, donc personne n'a exactement $j$ connaissances pour $j < k$. À l'étape $k$, $A$ part. C'est donc la seule personne qui part au cours de la soirée, et il faut que **tous les autres aient eu au moins $k + 1$ connaissances au début**, sans quoi un autre aurait quitté la soirée en même temps que $A$.

Après le départ de $A$, il reste $99$ personnes et plus personne ne part. Prenons l'une d'elles, $B$. Après le départ de $A$, elle a un certain nombre $d$ de connaissances parmi les $99$ restants. Si $d \geq k + 1$, alors à l'étape $d$ (qui arrive après l'étape $k$ et n'est pas dépassée, car $d \leq 98$) elle aurait exactement $d$ connaissances, puisque plus personne n'est parti entre-temps : elle partirait, contradiction. Donc $d \leq k$. Mais $B$ avait au moins $k + 1$ connaissances avant le départ de $A$, donc $d \geq k$. Ainsi $d = k$ et $B$ avait exactement $k + 1$ connaissances avant : **$B$ connaissait $A$.**

Cela vaut pour chacune des $99$ personnes restantes : $A$ connaît tout le monde, donc $k = 99$. Mais alors tout le monde aurait au moins $k + 1 = 100$ connaissances, ce qui est impossible.

**Conclusion.** Le plus grand nombre de personnes restantes est $98$.

## Going further

Le même argument, avec $n$ personnes au lieu de $100$, donne $n - 2$. Pour $4$ personnes, donne un exemple où deux personnes restent à la fin, et explique pourquoi trois ne peuvent pas rester.
