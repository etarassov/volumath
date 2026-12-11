---
id: "41518"
title: "Le chef et ses dix apprentis"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, algorithme, denombrement, paires, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64731 ; Московская математическая олимпиада, 77-я (2014), 11 класс, задача 4 (автор Косухин О.Н.)"
  url: "https://problems.ru/view_problem_details_new.php?id=64731"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/64731.html"
---

## Statement

Un chef pâtissier a dix apprentis, dont certains sont amis deux à deux. Chaque jour de travail, il désigne un ou plusieurs apprentis « de service ». Le soir, chaque apprenti de service emporte un gâteau pour chacun de ses amis qui n'est pas de service ce jour-là. Le chef ne sait pas qui est ami avec qui, et il apprend seulement, chaque soir, le nombre total de gâteaux disparus.

Peut-il, en $45$ jours de travail, savoir exactement quels apprentis sont amis et lesquels ne le sont pas ?

## Hints

1. Que se passe-t-il quand un seul apprenti est de service ? Que mesure alors le nombre de gâteaux ?
2. Mettre deux apprentis $A$ et $B$ de service ensemble : comparer avec les deux jours où chacun est seul de service. Comment l'amitié entre $A$ et $B$ se voit-elle ?
3. $45 = 9 + 36$. Combien y a-t-il de paires parmi $9$ apprentis ?

## Solution

Oui, il peut. Voici un plan de $45$ jours.

**Le plan.** Le chef met de côté un apprenti, $C$, et considère les neuf autres. Pendant $9$ jours, il met de service un seul de ces neuf apprentis à la fois. Puis, pendant $36$ jours (le nombre de paires parmi $9$ apprentis : $9 \times 8 : 2 = 36$), il met de service chacune des paires possibles de ces neuf apprentis. Cela fait bien $9 + 36 = 45$ jours.

**Un apprenti seul de service.** Si seul $A$ est de service, il emporte un gâteau pour chacun de ses amis (tous ses amis sont absents de service). Le nombre de gâteaux est donc le nombre $a$ d'amis de $A$ : le chef connaît ainsi le nombre d'amis de chacun des neuf apprentis.

**Deux apprentis de service.** Si $A$ et $B$ sont de service ensemble, $A$ emporte un gâteau pour chacun de ses amis sauf $B$ si $B$ est son ami, et $B$ de même. Le nombre de gâteaux est donc $a + b$ si $A$ et $B$ ne sont pas amis, et $a + b - 2$ s'ils le sont. Le chef compare ce nombre avec $a + b$, déjà connu : il sait si $A$ et $B$ sont amis. Il connaît donc toutes les amitiés entre les neuf premiers apprentis.

**L'apprenti $C$.** Pour un apprenti $A$ parmi les neuf, le chef connaît le nombre $a$ de ses amis. Il connaît aussi combien d'entre eux sont parmi les neuf premiers. La différence est $1$ si $C$ est ami avec $A$, et $0$ sinon. Il sait donc aussi qui est ami avec $C$.

**Conclusion.** Au bout de $45$ jours, le chef connaît toutes les amitiés.
