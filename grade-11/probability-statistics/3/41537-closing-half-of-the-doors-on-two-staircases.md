---
id: "41537"
title: "Fermer la moitié des portes de deux escaliers"
grade: 11
theme: probability-statistics
difficulty: 3
duration_min: 25
tags: [probabilite, denombrement, coefficients-binomiaux, equiprobabilite, combinaisons]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65292 ; Заочная олимпиада по теории вероятностей и статистике, 2009, задача 16"
  url: "https://problems.ru/view_problem_details_new.php?id=65292"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65292.html"
---

## Statement

Un immeuble a $n$ étages et deux escaliers, qui vont chacun du premier au dernier étage. Dans chaque escalier, entre deux étages consécutifs, il y a une porte, située sur le palier intermédiaire. (On peut passer de l'escalier à l'étage même si la porte est fermée à clef.)

Le gardien trouve qu'il y a trop de portes ouvertes. Il ferme à clef exactement la moitié des portes, choisies au hasard (tous les choix de la moitié des portes sont équiprobables).

Quelle est la probabilité qu'on puisse encore monter du premier étage jusqu'au dernier en ne passant que par des portes ouvertes ?

## Hints

1. Combien y a-t-il de portes en tout ? Combien le gardien en ferme-t-il ?
2. Entre l'étage $k$ et l'étage $k + 1$, il y a deux portes. Quand ne peut-on pas passer de l'étage $k$ à l'étage $k + 1$ ?
3. On peut monter exactement quand, entre deux étages consécutifs, au moins une des deux portes est ouverte. Que dire alors des portes fermées ?

## Solution

**Les portes.** Entre deux étages consécutifs, il y a deux portes, une par escalier. Il y a $n - 1$ paires d'étages consécutifs, donc $2(n-1)$ portes, dont le gardien en ferme $n - 1$.

**Quand peut-on monter ?** On peut monter de l'étage $k$ à l'étage $k+1$ si et seulement si l'une au moins des deux portes entre ces deux étages est ouverte. On peut donc monter du premier au dernier étage si et seulement si, pour chacun des $n - 1$ niveaux, les deux portes ne sont pas toutes les deux fermées.

**Cas favorables.** Comme il y a $n - 1$ portes fermées et $n - 1$ niveaux, et qu'un niveau ne peut avoir ses deux portes fermées, chaque niveau a **exactement une** porte fermée (sinon, par tiroirs, un niveau aurait deux portes fermées). Pour chaque niveau, on choisit laquelle des deux portes est fermée : $2$ choix. Il y a donc $2^{n-1}$ configurations favorables.

**Cas possibles.** Choisir les $n - 1$ portes fermées parmi $2(n-1)$ : $\binom{2(n-1)}{n-1}$ configurations, toutes équiprobables.

**Probabilité.**
$$P = \frac{2^{n-1}}{\binom{2(n-1)}{n-1}}.$$
Vérifications : pour $n = 2$, $P = \frac{2}{2} = 1$ (une seule porte fermée sur deux : on passe toujours) ; pour $n = 3$, $P = \frac{4}{6} = \frac{2}{3}$.
