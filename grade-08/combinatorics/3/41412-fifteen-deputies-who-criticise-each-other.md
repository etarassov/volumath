---
id: "41412"
title: "Quinze députés qui se critiquent"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [principe-des-tiroirs, paires, graphe, construction]
adapted_from: null
see_also: ["42223"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 34851 ; источник на сайте указан только как «web-сайт»"
  url: "https://problems.ru/view_problem_details_new.php?id=34851"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/34851.html"
---

## Statement

$15$ députés participent à un débat. Chacun, dans son intervention, critique exactement $k$ des $14$ autres députés.

Quelle est la plus petite valeur de $k$ pour laquelle on est **sûr** que deux députés se sont critiqués mutuellement ?

## Hints

1. Compte le nombre total de critiques, et compare-le au nombre de paires de députés.
2. Si aucune paire ne s'est critiquée mutuellement, chaque paire porte au plus une critique.
3. Pour montrer qu'une valeur plus petite ne suffit pas, assieds les députés autour d'une table ronde.

## Solution

**Avec $k = 8$, c'est sûr.** Il y a en tout $15 \times 8 = 120$ critiques. Le nombre de paires de députés est
$$\frac{15 \times 14}{2} = 105.$$
Si aucune paire ne s'était critiquée mutuellement, chaque paire porterait au plus une critique, et il y aurait au plus $105$ critiques. Comme $120 > 105$, une paire porte deux critiques : ces deux députés se sont critiqués l'un l'autre.

**Avec $k = 7$, ce n'est pas sûr.** Asseyons les $15$ députés autour d'une table ronde, et supposons que chacun critique les $7$ députés qui le suivent dans le sens des aiguilles d'une montre.

Si $A$ critique $B$, alors $B$ se trouve $d$ places après $A$, avec $1 \leq d \leq 7$. En continuant à tourner dans le même sens, on revient de $B$ à $A$ en $15 - d$ places, et $15 - d$ est compris entre $8$ et $14$. Donc $A$ n'est pas parmi les $7$ députés qui suivent $B$ : $B$ ne critique pas $A$. Personne ne s'est critiqué mutuellement.

Avec $k < 7$, il suffit que chacun critique les $k$ suivants : le même argument s'applique.

**La plus petite valeur est $k = 8$.**
