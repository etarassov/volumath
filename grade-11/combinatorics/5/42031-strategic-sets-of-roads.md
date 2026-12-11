---
id: "42031"
title: "Les ensembles stratégiques de routes"
grade: 11
theme: combinatorics
difficulty: 5
duration_min: 50
tags: [graphe, connexite, demonstration, disjonction-de-cas, raisonnement-par-l-absurde]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 107854 ; Московская математическая олимпиада, 61-я (1998), 9 класс, задача 4 (Скопенков А.Б.)"
  url: "https://problems.ru/view_problem_details_new.php?id=107854"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/107854.html"
---

## Statement

Dans le pays de Nashia, des bases militaires sont reliées par des routes. Un ensemble de routes est dit **important** si, après la fermeture de toutes ces routes, il existe deux bases qui ne sont plus reliées par un chemin de routes. Un ensemble important est dit **stratégique** s'il ne contient aucun ensemble important plus petit (c'est-à-dire strictement contenu dans lui).

Montrer que l'ensemble des routes qui appartiennent à **exactement un** de deux ensembles stratégiques différents est un ensemble important.

## Hints

1. Montrez d'abord que le réseau est connexe : sinon l'ensemble vide serait important.
2. Que se passe-t-il quand on ferme un ensemble stratégique ? Montrez qu'on obtient exactement deux groupes de bases, et que toutes les routes fermées vont d'un groupe à l'autre.
3. Si les deux ensembles stratégiques définissent les partages $A \cup B$ et $C \cup D$, regardez les quatre parties $K = A \cap C$, $L = A \cap D$, $M = B \cap C$, $N = B \cap D$.
4. Quelles routes sont dans exactement un des deux ensembles ? Fermez-les : quels deux groupes de bases sont séparés ?

## Solution

Le réseau est **connexe** : sinon, l'ensemble vide serait important, et ce serait le seul ensemble stratégique (il n'a aucun sous-ensemble strict), alors qu'on suppose qu'il y en a deux différents.

**Lemme.** Quand on ferme un ensemble stratégique $S$, les bases se répartissent en **exactement deux** groupes connexes, et chaque route fermée relie une base d'un groupe à une base de l'autre (aucune route fermée n'est à l'intérieur d'un groupe).

*Démonstration.* Après fermeture de $S$, l'ensemble des bases se répartit en groupes connexes, au moins deux puisque $S$ est important.

- Supposons qu'il y en ait au moins trois. Comme le réseau initial est connexe, il existe une route fermée $a$ qui relie deux groupes différents $X$ et $Y$ ; soit $Z$ un troisième groupe. Si l'on rouvre $a$, les groupes $X$ et $Y$ fusionnent, mais $Z$ reste séparé de $X \cup Y$ : l'ensemble $S \setminus \{a\}$ est encore important. C'est contraire à la minimalité de $S$.
- Supposons qu'une route fermée $b$ soit à l'intérieur d'un groupe. Si on la rouvre, la connexité ne change pas : $S \setminus \{b\}$ est encore important. Contradiction.

Il y a donc exactement deux groupes, et toute route fermée va de l'un à l'autre. Réciproquement toute route entre les deux groupes est fermée. $\square$

**Deux ensembles stratégiques.** Le premier ensemble $S_1$ sépare les bases en deux groupes $A$ et $B$ : $S_1$ est l'ensemble de toutes les routes entre $A$ et $B$. Le second, $S_2$, en deux groupes $C$ et $D$. Les partages $\{A, B\}$ et $\{C, D\}$ sont différents (puisque $S_1 \ne S_2$). Posons
$$K = A \cap C, \quad L = A \cap D, \quad M = B \cap C, \quad N = B \cap D .$$
Ces quatre ensembles sont deux à deux disjoints, et leur réunion est l'ensemble de toutes les bases.

**Au plus un des quatre ensembles est vide.** Les ensembles $A$, $B$, $C$, $D$ sont non vides, et $A = K \cup L$, $B = M \cup N$, $C = K \cup M$, $D = L \cup N$. Si deux des quatre ensembles étaient vides :

- $K$ et $L$ : $A$ serait vide ; de même pour $M, N$ ($B$), $K, M$ ($C$), $L, N$ ($D$).
- $K$ et $N$ : alors $A = L = D$ et $B = M = C$ : les partages seraient les mêmes.
- $L$ et $M$ : alors $A = K = C$ et $B = N = D$ : mêmes partages encore.

Tous les cas sont impossibles. Au plus un des quatre ensembles est vide.

**Les routes qui sont dans exactement un des deux ensembles.** Une route est dans $S_1$ si elle relie $A$ et $B$, dans $S_2$ si elle relie $C$ et $D$.

- Une route entre $K$ et $N$ ou entre $L$ et $M$ est dans $S_1$ et dans $S_2$.
- Une route entre $K$ et $M$ ou entre $L$ et $N$ est dans $S_1$ seulement ($K$ et $M$ sont tous deux dans $C$).
- Une route entre $K$ et $L$ ou entre $M$ et $N$ est dans $S_2$ seulement.
- Une route à l'intérieur de $K$, $L$, $M$ ou $N$ n'est dans aucun des deux.

Soit $S$ l'ensemble des routes qui sont dans exactement un des deux ensembles. Quand on le ferme, il ne reste aucune route entre $K \cup N$ et $L \cup M$ : les routes entre $K$ et $L$, $K$ et $M$, $N$ et $L$, $N$ et $M$ sont toutes dans $S$. Les bases de $K \cup N$ et celles de $L \cup M$ sont donc séparées. Ces deux ensembles sont non vides : $K \cup N$ vide voudrait dire que $K$ et $N$ sont tous deux vides, $L \cup M$ vide que $L$ et $M$ sont tous deux vides, ce qui n'arrive pas.

**Conclusion.** Après fermeture de $S$, il existe deux bases non reliées : $S$ est un ensemble important.
