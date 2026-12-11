---
id: "41436"
title: "Exactement neuf bonnes réponses sur dix"
grade: 9
theme: probability-statistics
difficulty: 1
duration_min: 5
tags: [permutations, probabilite, raisonnement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65767 ; Заочная олимпиада по теории вероятностей и статистике, 2016, задача 3"
  url: "https://problems.ru/view_problem_details_new.php?id=65767"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65767.html"
---

## Statement

Un exercice d'anglais présente $10$ expressions anglaises et leurs $10$ traductions françaises, mélangées. Il faut associer chaque expression à sa traduction, chaque traduction servant une seule fois. Chaque association correcte rapporte $1$ point : on peut donc obtenir de $0$ à $10$ points.

Vasco ne connaît rien et associe tout au hasard. Quelle est la probabilité qu'il obtienne exactement $9$ points ?

## Hints

1. Suppose que $9$ associations sont justes. Il reste une expression et une traduction. Que peut-on dire de la dernière association ?

## Solution

Supposons que $9$ des associations soient correctes. Il reste alors une seule expression et une seule traduction non utilisées. Comme les $9$ autres traductions sont déjà prises par leurs bonnes expressions, la traduction restante est forcément celle de l'expression restante : la dixième association est correcte, elle aussi.

Il est donc impossible d'obtenir exactement $9$ points : on a $10$ points, ou au plus $8$.

**La probabilité est $0$.**

## Going further

Quelle est la probabilité d'obtenir $10$ points ? Il y a $10! = 3\,628\,800$ façons d'associer, toutes également probables, et une seule est entièrement juste.
