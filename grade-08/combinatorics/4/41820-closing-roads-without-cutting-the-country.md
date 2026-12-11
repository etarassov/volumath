---
id: "41820"
title: "Fermer des routes sans couper le pays"
grade: 8
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [graphe, connexite, arbre, maximum, minoration, denombrement, construction]
adapted_from: null
see_also: ["41909"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30792 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 13, «Графы-2», задача 14"
  url: "https://problems.ru/view_problem_details_new.php?id=30792"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30792.html"
---

## Statement

Un pays compte $30$ villes, et chaque ville est reliée à chacune des autres par une route directe.

Quel est le plus grand nombre de routes que l'on peut fermer pour travaux, de sorte qu'on puisse encore aller de n'importe quelle ville à n'importe quelle autre (en passant éventuellement par d'autres villes) ?

## Hints

1. Combien de routes y a-t-il au départ ?
2. Cherche le **plus petit** nombre de routes qu'il faut garder pour que le pays reste « d'un seul tenant ». Donne un exemple avec peu de routes.
3. Pour montrer qu'il en faut au moins un certain nombre, fais « grossir » un groupe de villes atteintes : à chaque étape, on ajoute une nouvelle ville grâce à une nouvelle route.

## Solution

**Au départ.** Il y a $\dfrac{30 \times 29}{2} = 435$ routes (chaque ville est reliée aux $29$ autres, et chaque route est comptée deux fois).

**On peut garder seulement $29$ routes.** Choisissons une ville $V$ et gardons uniquement les $29$ routes qui partent de $V$. De n'importe quelle ville, on atteint n'importe quelle autre en passant par $V$.

**Il faut garder au moins $29$ routes.** Supposons qu'on puisse aller de n'importe quelle ville à n'importe quelle autre. Partons d'une ville $A$, et formons un groupe $G$ qui ne contient d'abord que $A$. Tant que $G$ ne contient pas toutes les villes, il existe une route qui sort de $G$ (sinon on ne pourrait pas aller d'une ville de $G$ à une ville hors de $G$). Elle mène à une ville nouvelle, que l'on ajoute à $G$. Cette route est **nouvelle** à chaque étape, car elle a une extrémité hors de $G$ alors que toutes les routes déjà choisies sont entièrement dans $G$. On répète $29$ fois pour atteindre les $30$ villes : on a repéré $29$ routes différentes.

On ne peut donc pas fermer plus de $435 - 29$ routes, et on peut en fermer exactement ce nombre.

**Conclusion :** le plus grand nombre de routes que l'on peut fermer est $435 - 29 = 406$.
