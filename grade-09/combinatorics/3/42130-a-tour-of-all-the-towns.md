---
id: "42130"
title: "Passer une fois par chaque ville"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe-oriente, tournoi, recurrence, demonstration, chemin]
adapted_from: null
see_also: ["41451", "42108"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31089 ; Иванов С.В., « Математический кружок », глава 5 « Графы », задача 21"
  url: "https://problems.ru/view_problem_details_new.php?id=31089"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31089.html"
---

## Statement

Dans un pays, deux villes quelconques sont reliées par une route à sens unique.

Montrer qu'on peut visiter toutes les villes en passant exactement une fois par chacune, en suivant le sens des routes.

## Hints

1. Essayez avec $3$ villes, puis avec $4$ : cherchez un trajet.
2. Raisonnez par récurrence : on suppose qu'on sait faire avec $n$ villes et on ajoute une ville.
3. Où peut-on insérer la nouvelle ville dans le trajet ? Regardez d'abord si elle peut être mise au début ou à la fin.

## Solution

On raisonne par récurrence sur le nombre $n$ de villes.

Avec $1$ ville, il n'y a rien à faire. Avec $2$ villes $X$ et $Y$, la route entre elles est à sens unique, disons de $X$ vers $Y$ : le trajet $X \to Y$ convient.

Supposons qu'on sache trouver un trajet pour $n$ villes, et considérons $n + 1$ villes. Retirons l'une d'elles, $V$. Par hypothèse, on peut visiter les $n$ autres villes dans un certain ordre $v_1 \to v_2 \to \cdots \to v_n$ (chaque route $v_i \to v_{i+1}$ est dans le bon sens). Il faut insérer $V$. Trois cas :

- **Si la route entre $V$ et $v_1$ va de $V$ vers $v_1$** : on commence par $V$ : $V \to v_1 \to \cdots \to v_n$.
- **Si la route entre $v_n$ et $V$ va de $v_n$ vers $V$** : on finit par $V$ : $v_1 \to \cdots \to v_n \to V$.
- **Sinon**, la route va de $v_1$ vers $V$, et de $V$ vers $v_n$. Soit $j$ le plus petit indice tel que la route entre $V$ et $v_j$ aille de $V$ vers $v_j$ (il existe, car c'est vrai pour $j = n$, et $j \geqslant 2$ car la route entre $v_1$ et $V$ va de $v_1$ vers $V$). Pour $j - 1$, la route ne va pas de $V$ vers $v_{j-1}$ : elle va donc de $v_{j-1}$ vers $V$. Le trajet
$$v_1 \to \cdots \to v_{j-1} \to V \to v_j \to \cdots \to v_n$$
convient.

Dans les trois cas, on obtient un trajet qui visite les $n + 1$ villes une fois chacune. $\blacksquare$

## Going further

Peut-on toujours revenir au point de départ à la fin du trajet ? Donnez un exemple de pays à trois villes où ce n'est pas possible.
