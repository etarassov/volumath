---
id: "42211"
title: "Rendre les routes à sens unique pour atteindre toutes les villes"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [graphe, graphe-oriente, connexite, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30822 ; книга Автор Генкин С.А., Итенберг И.В., Фомин Д.В. Год издания 1994 Название Ленинградские математические кружки глава Номер 13 Название Графы-2 задача Номер 044"
  url: "https://problems.ru/view_problem_details_new.php?id=30822"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30822.html"
---
## Statement

Dans un pays, des villes sont reliées par des routes, et l'on peut aller de n'importe quelle ville à n'importe quelle autre en suivant les routes.

On décide de mettre toutes les routes à sens unique. Montrer qu'on peut choisir le sens de chaque route de façon qu'il existe une ville d'où l'on puisse aller à toutes les autres en respectant les sens.

## Hints

1. Choisis une ville $A$, qui sera la ville de départ. Quelles villes peut-on atteindre en une seule route ?
2. Range les villes par « distance » à $A$ : d'abord celles qui sont à une route de $A$, puis celles qui sont à deux routes, et ainsi de suite.
3. Oriente chaque route, quand c'est possible, de la ville la plus proche vers la ville la plus éloignée. Que faire des routes qui relient deux villes à la même distance de $A$ ?

## Solution

Fixons une ville $A$ et rangeons les villes par couches :

- la couche $0$ est formée de $A$ seule ;
- la couche $1$ est formée des villes reliées directement à $A$ par une route ;
- la couche $2$ est formée des villes qui ne sont pas dans les couches précédentes mais sont reliées à une ville de la couche $1$ ;
- et ainsi de suite : la couche $k+1$ est formée des villes reliées à une ville de la couche $k$ et qui n'appartiennent à aucune couche précédente.

Comme le pays est connexe (on peut aller de $A$ à n'importe quelle ville par des routes), chaque ville est dans une des couches.

**On choisit les sens.**

- Pour une route qui relie une ville de la couche $k$ à une ville de la couche $k+1$ : on la met à sens unique **vers** la couche $k+1$ (du plus proche vers le plus éloigné).
- Pour les autres routes, qui relient deux villes de la même couche, on choisit un sens quelconque : cela ne gêne pas.

**Vérification.** Montrons par récurrence sur $k$ qu'on peut aller de $A$ à toute ville de la couche $k$. Pour $k = 0$, c'est $A$ elle-même. Si c'est vrai pour la couche $k$, soit $V$ une ville de la couche $k+1$ : elle est reliée à une ville $U$ de la couche $k$, et la route $UV$ est orientée de $U$ vers $V$. On va de $A$ à $U$ par hypothèse, puis de $U$ à $V$.

**Conclusion.** La ville $A$ convient : on peut aller de $A$ à toutes les autres villes en respectant les sens.
