---
id: "41771"
title: "Peser vingt pastèques avec peu de poids différents"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [denombrement, minimum, parite, majoration, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65515 ; Окружная олимпиада (Москва), 2015, 9 класс, задача 9.6"
  url: "https://problems.ru/view_problem_details_new.php?id=65515"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65515.html"
---

## Statement

Un marchand de pastèques pèse l'une après l'autre $20$ pastèques de masses $1$ kg, $2$ kg, $3$ kg, $\ldots$, $20$ kg. À chaque pesée, il équilibre la pastèque, posée sur un plateau, avec **un ou deux poids** posés sur l'autre plateau (les deux poids peuvent être identiques). Il note sur une feuille les masses des poids utilisés. Toutes les masses des poids sont des nombres entiers de kilogrammes.

Quel est le plus petit nombre de masses **différentes** qui ont pu figurer sur sa feuille ?

## Hints

1. Essayez de trouver un petit ensemble de poids qui permet de peser toutes les pastèques, par exemple en commençant par $1, 3, 5, 7, 9, 10$.
2. Avec $5$ masses différentes, combien de pesées différentes (un poids, ou deux poids) peut-on réaliser, au maximum ?
3. Parmi les $20$ pastèques, combien ont une masse impaire ? Combien de pesées permettent d'équilibrer une pastèque de masse impaire ?

## Solution

**Six masses suffisent.** Les poids de $1, 3, 5, 7, 9$ et $10$ kg permettent de peser toutes les pastèques avec un ou deux poids :
$1 = 1$ ; $2 = 1 + 1$ ; $3 = 3$ ; $4 = 3 + 1$ ; $5 = 5$ ; $6 = 5 + 1$ ; $7 = 7$ ; $8 = 7 + 1$ ; $9 = 9$ ; $10 = 10$ ; $11 = 10 + 1$ ; $12 = 9 + 3$ ; $13 = 10 + 3$ ; $14 = 9 + 5$ ; $15 = 10 + 5$ ; $16 = 9 + 7$ ; $17 = 10 + 7$ ; $18 = 9 + 9$ ; $19 = 10 + 9$ ; $20 = 10 + 10$.

**Cinq masses ne suffisent pas.** Supposons que le marchand n'ait utilisé que $5$ masses différentes. Il y a alors $5$ pesées avec un seul poids, $5$ pesées avec deux poids identiques, et $\binom{5}{2} = 10$ pesées avec deux poids différents : $20$ pesées possibles en tout. Comme il y a $20$ pastèques de masses différentes, et qu'une même pesée ne peut équilibrer qu'une seule masse, il faudrait que **chaque** pesée possible serve exactement une fois, donc que ces $20$ pesées donnent les $20$ masses $1, \ldots, 20$ chacune une fois.

Il y a $10$ pastèques de masse impaire. Soit $k$ le nombre de poids de masse impaire parmi les $5$, donc $5 - k$ ont une masse paire. Une pesée donne une masse impaire dans exactement deux cas : un seul poids de masse impaire, ou deux poids dont l'un est impair et l'autre pair (deux poids impairs ou deux poids pairs donnent une masse paire). Il y a $k$ pesées du premier type et $k(5-k)$ du second : le nombre de pesées de masse impaire est
$$k + k(5 - k) = 6k - k^2.$$
Or pour $k = 0, 1, 2, 3, 4, 5$, cette expression vaut $0, 5, 8, 9, 8, 5$. Elle n'est jamais égale à $10$. C'est contradictoire.

**Réponse : $6$ masses différentes au minimum.**
