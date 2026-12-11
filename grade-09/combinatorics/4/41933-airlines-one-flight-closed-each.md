---
id: "41933"
title: "Une liaison fermée par compagnie"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, connexite, cycle, demonstration, disjonction-de-cas]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109700 ; Всероссийская олимпиада по математике, 1999, 4-й этап, 9 класс, задача 99.5.9.2 (автор Карпов Д.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=109700"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/109700.html"
---

## Statement

Dans un pays, certaines paires de villes sont reliées par des vols directs, assurés par l'une de $N$ compagnies aériennes. De **chaque** ville partent exactement un vol de chaque compagnie. Chaque vol fonctionne dans les deux sens, et l'on peut aller de n'importe quelle ville à n'importe quelle autre, avec correspondances.

À cause d'une crise, $N - 1$ vols sont supprimés, mais **aucune** compagnie ne supprime plus d'un vol.

Montrer qu'on peut encore aller de n'importe quelle ville à n'importe quelle autre.

## Hints

1. Comme $N - 1$ vols sont fermés et qu'il y a $N$ compagnies, que peut-on dire d'une des compagnies ?
2. Regarde un vol supprimé, d'une compagnie $c$, entre deux villes $X$ et $Y$. Peux-tu retrouver un chemin de $X$ à $Y$ sans ce vol ?
3. Utilise uniquement les vols de la compagnie qui n'a rien supprimé et de la compagnie $c$. Que forment, ensemble, ces vols ?
4. Partir de $X$, aller à $Y$ par le vol supprimé, puis alterner un vol de l'autre compagnie, un vol de la compagnie $c$, etc. Où arrive-t-on ?

## Solution

Comme $N - 1$ vols sont supprimés et qu'aucune des $N$ compagnies n'en supprime plus d'un, au moins une compagnie, disons la compagnie $1$, n'a supprimé **aucun** vol.

Prenons un vol supprimé quelconque, de la compagnie $c \neq 1$, entre deux villes $X$ et $Y$. Montrons qu'on peut encore aller de $X$ à $Y$ sans ce vol, en n'utilisant que des vols qui subsistent.

Regardons seulement les vols de la compagnie $1$ et ceux de la compagnie $c$. Chaque ville a exactement un vol de la compagnie $1$ et exactement un vol de la compagnie $c$. Partons de $X$, allons à $Y$ par le vol supprimé de la compagnie $c$, puis suivons le vol de la compagnie $1$ qui part de $Y$, puis le vol de la compagnie $c$ qui part de la ville atteinte, et ainsi de suite en alternant les deux compagnies. À chaque ville, il n'y a qu'un seul choix : on ne peut ni être bloqué ni hésiter. Comme il y a un nombre fini de villes, on finit par revenir à la ville de départ $X$ (c'est la première ville revue, puisque le chemin alterne sans choix et que l'on peut le parcourir à l'envers). Les villes parcourues forment une **boucle**.

Dans cette boucle, les vols de la compagnie $c$ autres que celui de $X$ à $Y$ n'ont pas été supprimés : la compagnie $c$ n'a supprimé que ce vol-là. Les vols de la compagnie $1$ n'ont pas été supprimés non plus. Le reste de la boucle donne donc un trajet de $Y$ à $X$ qui n'utilise que des vols qui subsistent.

**Conclusion.** Chaque vol supprimé peut être contourné par des vols restants. Donc tout trajet qui existait au départ entre deux villes peut être remplacé par un trajet qui n'utilise que des vols qui subsistent. On peut toujours aller de n'importe quelle ville à n'importe quelle autre.

## Going further

La condition « chaque compagnie supprime au plus un vol » est-elle importante ? Trouve un petit exemple avec $N = 2$ compagnies où l'on supprime deux vols de la même compagnie et où le pays est coupé en deux.
