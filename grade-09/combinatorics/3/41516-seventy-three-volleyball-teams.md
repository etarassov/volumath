---
id: "41516"
title: "Un tournoi de volley à soixante-treize équipes"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [denombrement, tournoi, divisibilite, nombres-premiers, double-comptage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116600 ; Всероссийская олимпиада по математике, 2011-2012, вариант 3, 11 класс, задача 11.6 (автор Агаханов Н.Х.)"
  url: "https://problems.ru/view_problem_details_new.php?id=116600"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/116600.html"
---

## Statement

Dans un tournoi de volley-ball, $73$ équipes se rencontrent : chaque équipe joue exactement une fois contre chacune des autres. Il n'y a pas de match nul. À la fin, on partage les équipes en deux groupes non vides tels que chaque équipe du premier groupe a gagné exactement $n$ matchs et chaque équipe du second groupe a gagné exactement $m$ matchs.

Se peut-il que $m \neq n$ ?

## Hints

1. Combien y a-t-il de matchs en tout ? Combien de victoires au total ?
2. Notons $x$ le nombre d'équipes du premier groupe. Écrire l'égalité qui exprime le nombre total de victoires.
3. Montrer que $73$ divise $x(n - m)$. Que sait-on de $73$ ?

## Solution

**Le nombre de victoires.** Chaque équipe joue contre $72$ autres, donc il y a $73 \times 72 : 2 = 73 \times 36$ matchs. Comme chaque match donne une victoire et une seule, il y a $73 \times 36$ victoires au total.

**Une équation.** Soit $x$ le nombre d'équipes du premier groupe, avec $1 \leqslant x \leqslant 72$ (les deux groupes ne sont pas vides). Le nombre total de victoires s'écrit $xn + (73 - x)m$. Donc
$$xn + (73 - x)m = 73 \times 36.$$
On en tire $x(n - m) = 73(36 - m)$ : le nombre $x(n - m)$ est un multiple de $73$.

**Utiliser que $73$ est premier.** Comme $73$ est un nombre premier, il divise $x$ ou $n - m$. Or $1 \leqslant x \leqslant 72$, donc $73$ ne divise pas $x$. Donc $73$ divise $n - m$. Mais $n$ et $m$ sont des nombres de victoires, donc compris entre $0$ et $72$, et $|n - m| \leqslant 72$. Le seul multiple de $73$ entre $-72$ et $72$ est $0$ : $n = m$.

**Conclusion.** Non, on ne peut pas avoir $m \neq n$.

## Going further

Que se passe-t-il avec $72$ équipes ? Que dit l'argument quand le nombre d'équipes n'est pas premier ?
