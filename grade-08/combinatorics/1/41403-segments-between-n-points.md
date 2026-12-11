---
id: "41403"
title: "Combien de segments entre n points ?"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, paires, double-comptage]
adapted_from: null
see_also: ["41404", "0153"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60381 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», 2002, гл. 2 «Комбинаторика», § 3, задача 02.047"
  url: "https://problems.ru/view_problem_details_new.php?id=60381"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60381.html"
---

## Statement

On a marqué $n$ points dans le plan. On trace tous les segments dont les deux extrémités sont parmi ces points.

a) Combien trace-t-on de segments quand $n = 6$ ?

b) Combien en trace-t-on pour $n$ points quelconques ?

## Hints

1. De chaque point partent des segments vers tous les autres points. Combien ?
2. Si l'on additionne ces nombres pour tous les points, chaque segment est compté plusieurs fois. Combien de fois ?

## Solution

**a)** De chacun des $6$ points partent $5$ segments, un vers chacun des autres points. En additionnant, on trouve $6 \times 5 = 30$. Mais chaque segment a deux extrémités, donc il a été compté deux fois, une fois depuis chaque bout. Il y a donc $30 : 2 = 15$ segments.

**b)** Le même raisonnement donne : de chaque point partent $n - 1$ segments, ce qui fait $n(n-1)$ en additionnant, et chaque segment est compté deux fois. Le nombre de segments est
$$\frac{n(n-1)}{2}.$$

**Réponses : a) $15$ segments ; b) $\frac{n(n-1)}{2}$ segments.**

## Going further

C'est aussi le nombre de poignées de main quand $n$ personnes se saluent toutes deux à deux, ou le nombre de matchs d'un tournoi où chacune de $n$ équipes rencontre une fois chacune des autres : c'est toujours le nombre de façons de choisir deux objets parmi $n$.
