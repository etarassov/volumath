---
id: "41547"
title: "Les promenades fermées d'un escargot sur du papier quadrillé"
grade: 12
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [denombrement, coefficients-binomiaux, bijection, reformulation, chemins, quadrillage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78237 ; Московская математическая олимпиада, 23-я (1960), 10 класс, 2-й тур, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=78237"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78237.html"
---

## Statement

Un escargot rampe le long des lignes d'un papier quadrillé. Il parcourt un chemin de longueur $2n$ (formé de $2n$ pas de longueur $1$, chacun vers la droite, la gauche, le haut ou le bas), en partant et en revenant au même nœud du quadrillage.

Montrer que le nombre de chemins possibles est $\binom{2n}{n}^2$.

## Hints

1. Vérifier pour $n = 1$ : il y a $4$ chemins, et $\binom{2}{1}^2 = 4$.
2. Chaque pas change $x$ de $\pm 1$ ou $y$ de $\pm 1$. Essayer de changer de repère en faisant tourner la figure de $45°$ : chaque pas devient un couple de deux changements de $\pm 1$.
3. Poser, pour un pas de composantes $(a, b)$, $u = a + b$ et $v = a - b$. Quelles valeurs prennent $u$ et $v$ ? À quelle condition le chemin est-il fermé ?

## Solution

**Un changement de repère.** Un pas est l'un des quatre vecteurs $(1, 0)$, $(-1, 0)$, $(0, 1)$, $(0, -1)$. Pour un pas $(a, b)$, posons $u = a + b$ et $v = a - b$. Alors :

| Pas | Droite $(1,0)$ | Gauche $(-1,0)$ | Haut $(0,1)$ | Bas $(0,-1)$ |
|---|---|---|---|---|
| $u$ | $+1$ | $-1$ | $+1$ | $-1$ |
| $v$ | $+1$ | $-1$ | $-1$ | $+1$ |

Chacun des quatre pas correspond à **un seul** des quatre couples $(u, v) \in \{+1, -1\}^2$, et inversement. Un chemin de $2n$ pas correspond donc exactement à deux suites de $2n$ signes $\pm 1$ : la suite des $u$ et la suite des $v$, qu'on peut choisir indépendamment.

**La condition « chemin fermé ».** Après $2n$ pas, le déplacement total est $(X, Y) = \left(\sum a, \sum b\right)$. On a $\sum u = X + Y$ et $\sum v = X - Y$. Le chemin est fermé si et seulement si $X = Y = 0$, c'est-à-dire si et seulement si $\sum u = 0$ et $\sum v = 0$.

**Compter.** Une suite de $2n$ signes $\pm 1$ de somme nulle contient exactement $n$ signes $+$ : il y en a $\binom{2n}{n}$ (on choisit les positions des $+$). Les suites $u$ et $v$ se choisissent indépendamment, donc le nombre de chemins fermés est
$$\binom{2n}{n} \times \binom{2n}{n} = \binom{2n}{n}^2.$$

## Going further

Vérifier la formule pour $n = 2$ : $\binom{4}{2}^2 = 36$. Combien de chemins fermés de $4$ pas peut-on énumérer directement ?
