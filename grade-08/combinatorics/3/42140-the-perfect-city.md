---
id: "42140"
title: "La Ville Parfaite"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, graphe-planaire, construction, degre]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109425 ; Математический праздник, 2007, 6 класс, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=109425"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/109425.html"
---

## Statement

Dans la Ville Parfaite, il y a six places. De chaque place partent exactement trois rues rectilignes, qui mènent à trois autres places. Deux rues ne se croisent jamais.

De plus, à chaque place, parmi les trois rues qui en partent, l'une passe à l'intérieur de l'angle formé par les deux autres.

Dessinez un plan possible de cette ville.

## Hints

1. Combien y a-t-il de rues au total ? ($6$ places, trois rues par place, chaque rue ayant deux bouts.)
2. Pensez à deux triangles, l'un dans l'autre, avec des segments qui les relient.
3. Si le petit triangle est une simple réduction du grand, la condition sur l'angle n'est pas vérifiée aux places du petit triangle. Essayez de « retourner » le petit triangle.

## Solution

Il y a $6 \times 3 \div 2 = 9$ rues. Voici un plan qui convient, avec les places $A, B, C$ pour le grand triangle et $P, Q, R$ pour le petit :

![Un plan de la Ville Parfaite](42140-figure-1.svg)

Les neuf rues sont $AB$, $AC$, $BC$ (le grand triangle), $PQ$, $QR$, $PR$ (le petit triangle), et $AP$, $BQ$, $CR$ (qui relient les deux triangles). De chaque place partent bien trois rues, et aucune rue n'en coupe une autre.

Vérifions la condition sur l'angle, place par place :

- en $A$, la rue $AP$ est entre les rues $AC$ et $AB$ ;
- en $B$, la rue $BQ$ est entre les rues $BA$ et $BC$ ;
- en $C$, la rue $CR$ est entre les rues $CB$ et $CA$ ;
- en $P$, la rue $PQ$ est entre les rues $PR$ et $PA$ ;
- en $Q$, la rue $QR$ est entre les rues $QP$ et $QB$ ;
- en $R$, la rue $RP$ est entre les rues $RQ$ et $RC$.

Ces affirmations se lisent sur la figure. Le petit triangle est « retourné » : il pointe vers la gauche, alors que le grand pointe vers la droite. Si le petit triangle était simplement une réduction du grand, à chacune de ses places la rue qui part vers le grand triangle s'éloignerait de l'angle formé par les deux côtés du petit : la condition ne serait pas vérifiée.
