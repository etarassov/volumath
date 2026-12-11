---
id: "41778"
title: "Cinquante-sept lignes de bus : combien d'arrêts par ligne ?"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [double-comptage, graphe, denombrement, equation]
adapted_from: null
see_also: ["41777"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 76535 ; Московская математическая олимпиада, 1946 (9-я), 9-10 классы, 2-й тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=76535"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/76535.html"
---

## Statement

Une ville a $57$ lignes de bus. On sait que :

1. de n'importe quel arrêt on peut aller à n'importe quel autre arrêt **sans changer de ligne** ;
2. pour deux lignes quelconques, il y a **un seul** arrêt où on peut passer de l'une à l'autre ;
3. chaque ligne a **au moins trois arrêts**.

Combien d'arrêts a chacune des $57$ lignes ?

## Hints

1. Fixez une ligne $a$ avec $n$ arrêts, et un arrêt $B$ hors de $a$. Combien de lignes passent par $B$ ?
2. Montrez que toute ligne qui ne passe pas par $B$ a aussi $n$ arrêts.
3. Montrez qu'il passe $n$ lignes par chaque arrêt. Combien de lignes coupent la ligne $a$ ? En déduire une équation en $n$.

## Solution

Soit $a$ une ligne de $n$ arrêts et $B$ un arrêt qui n'est pas sur $a$ (il en existe, car sinon une autre ligne, qui a au moins trois arrêts, aurait plusieurs arrêts communs avec $a$).

**Exactement $n$ lignes passent par $B$.** Chaque ligne passant par $B$ coupe $a$ en un arrêt, et deux lignes différentes par $B$ coupent $a$ en des arrêts différents (sinon elles auraient deux arrêts communs). Réciproquement, chacun des $n$ arrêts de $a$ est relié à $B$ par une ligne. On a donc une correspondance entre les lignes par $B$ et les arrêts de $a$.

**Toute ligne $b$ qui ne passe pas par $B$ a $n$ arrêts.** Le même raisonnement avec $b$ à la place de $a$ montre que le nombre d'arrêts de $b$ est le nombre de lignes passant par $B$, c'est-à-dire $n$.

**Il passe $n$ lignes par chaque arrêt $A$ de $a$.** Sur la ligne $AB$ (la ligne qui relie $A$ et $B$), prenons un arrêt $C$ différent de $A$ et de $B$ (il y en a un, car chaque ligne a au moins trois arrêts). Il existe une ligne $c$ passant par $C$ et différente de $AB$ (par exemple une ligne reliant $C$ à un arrêt hors de $AB$). La ligne $c$ ne passe pas par $B$ (sinon elle aurait deux arrêts communs $B$ et $C$ avec $AB$), donc elle a $n$ arrêts. Elle ne passe pas non plus par $A$ (même raison). Le raisonnement précédent, appliqué à la ligne $c$ et à l'arrêt $A$ qui n'est pas sur $c$, montre qu'il passe exactement $n$ lignes par $A$.

**Le nombre de lignes.** Chacune des autres lignes coupe $a$ en un seul arrêt. Chaque arrêt de $a$ porte $n - 1$ lignes autres que $a$ ; ces lignes sont toutes différentes (deux lignes autres que $a$ qui passent par deux arrêts différents de $a$ sont distinctes, sinon elles auraient deux arrêts communs avec $a$). Le nombre total de lignes est
$$1 + n(n - 1).$$
Comme il y en a $57$, on résout $n(n-1) = 56$, soit $n = 8$ (car $8 \times 7 = 56$, et $n(n-1)$ est croissant pour $n \geqslant 1$).

**Réponse : chaque ligne a $8$ arrêts.**
