---
id: "41838"
title: "Les routes à sens unique de Léonardie"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [double-comptage, somme, graphe-oriente, raisonnement-par-l-absurde, demonstration]
adapted_from: null
see_also: ["41451"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65063 ; Олимпиада имени Леонарда Эйлера (для 8 классов), 2009, 1-й тур, задача 4 (автор Н. Гравин)"
  url: "https://problems.ru/view_problem_details_new.php?id=65063"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65063.html"
---

## Statement

Dans le pays de Léonardie, toutes les routes sont à sens unique. Chaque route relie deux villes sans passer par une autre ville, et entre deux villes il y a au plus une route.

Le service de statistiques a calculé, pour chaque ville $V$ :

- le nombre $a_V$ : la **somme des populations** des villes d'où part une route qui arrive en $V$ ;
- le nombre $b_V$ : la **somme des populations** des villes où arrive une route qui part de $V$.

Démontrer que, pour au moins une ville, $a_V \geqslant b_V$.

## Hints

1. Raisonne par l'absurde : supposons $a_V < b_V$ pour toutes les villes $V$.
2. Pour chaque ville $V$, multiplie la différence $a_V - b_V$ par la population de $V$, puis additionne sur toutes les villes. Quel est le signe ?
3. Regarde comment une route $U \to W$ intervient dans cette somme.

## Solution

Notons $p_V$ la population de la ville $V$. Considérons la somme
$$S = \sum_V p_V\,(a_V - b_V),$$
sur toutes les villes $V$.

**La somme $S$ vaut $0$.** Regardons une route à sens unique $U \to W$. Elle contribue à $a_W$ pour la quantité $p_U$ : dans $S$, cela apparaît comme $+\,p_W\,p_U$. Elle contribue aussi à $b_U$ pour la quantité $p_W$ : dans $S$, cela apparaît comme $-\,p_U\,p_W$. Ces deux contributions s'annulent. Toutes les routes se compensent ainsi, donc $S = 0$.

**Conclusion par l'absurde.** Si l'on avait $a_V < b_V$ pour **toutes** les villes, chaque terme $p_V(a_V - b_V)$ serait strictement négatif, donc $S < 0$ : contradiction avec $S = 0$. Il existe donc au moins une ville $V$ telle que $a_V \geqslant b_V$.
