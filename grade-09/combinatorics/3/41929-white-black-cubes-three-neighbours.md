---
id: "41929"
title: "Des cubes blancs et noirs à trois voisins"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe, double-comptage, parite, cube, construction, coloriage]
adapted_from: null
see_also: ["0713"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116993 ; Турнир городов, 14-й (1992/1993), осенний тур, основной вариант, 10-11 класс, задача 2 ; Московская математическая регата, 2012/13, 10 класс, задача 10.3.3 (auteur Токарев С.И.)"
  url: "https://problems.ru/view_problem_details_new.php?id=116993"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/116993.html"
---

## Statement

Un cube d'arête $n$ est formé de petits cubes d'arête $1$, blancs ou noirs, de sorte que chaque cube blanc a une face commune avec **exactement trois** cubes noirs, et chaque cube noir une face commune avec **exactement trois** cubes blancs.

Pour quelles valeurs de $n$ est-ce possible ?

## Hints

1. Compte les faces communes entre un cube blanc et un cube noir. Combien y en a-t-il quand on regarde les cubes blancs ? Quand on regarde les cubes noirs ?
2. Que peut-on dire du nombre de cubes blancs et du nombre de cubes noirs ? Combien y a-t-il de petits cubes au total ?
3. Pour construire un exemple avec $n = 2$, colorie la couche du bas comme un damier et la couche du haut comme un damier inversé.
4. Pour $n$ pair, découpe le cube en cubes d'arête $2$ et colorie chacun de façon à ce que deux cubes d'arête $2$ voisins se touchent par des faces de même couleur.

## Solution

**La réponse : pour tous les $n$ pairs.**

**Une condition nécessaire.** Comptons de deux façons les faces communes à un cube blanc et à un cube noir. Chaque cube blanc en a $3$, donc il y en a $3 \times (\text{nombre de cubes blancs})$. Chaque cube noir en a aussi $3$, donc il y en a $3 \times (\text{nombre de cubes noirs})$. Les deux nombres sont égaux : il y a **autant de cubes blancs que de cubes noirs**. Le nombre total de petits cubes, $n^3$, est donc pair. Cela impose que $n$ est pair.

**Une construction pour $n$ pair.** Repérons chaque petit cube par ses trois coordonnées $(x, y, z)$, chacune comprise entre $0$ et $n - 1$. Attribuons à chaque entier $t$ le nombre $g(t)$ égal à $0$ si $t$ a pour reste $0$ ou $3$ dans la division par $4$, et à $1$ si le reste est $1$ ou $2$ :
$$g(0), g(1), g(2), g(3), g(4), g(5), \ldots = 0, 1, 1, 0, 0, 1, 1, 0, \ldots$$
Colorions le cube $(x, y, z)$ en **blanc** si $g(x) + g(y) + g(z)$ est pair, et en **noir** s'il est impair.

*Vérification.* Regroupons les valeurs de $t$ par couples $\{0, 1\}, \{2, 3\}, \{4, 5\}, \ldots$. Dans un couple, les deux valeurs de $g$ sont **différentes** ; entre deux couples voisins (de $1$ à $2$, de $3$ à $4$, …), les deux valeurs de $g$ sont **égales**.

Prenons un petit cube $(x, y, z)$. Dans chacune des trois directions, il a un voisin « partenaire » (celui du même couple, qui existe car $n$ est pair) et éventuellement un autre voisin dans le couple d'à côté.

- Le voisin partenaire dans une direction change la valeur de $g$ pour une coordonnée, donc change la parité de la somme : il a **l'autre couleur**.
- L'autre voisin dans cette direction (s'il existe) a la même valeur de $g$ : il a **la même couleur**.

Chaque petit cube a donc exactement **trois voisins de l'autre couleur**, un dans chaque direction. La condition est remplie.

**Conclusion.** C'est possible exactement quand $n$ est pair.

## Going further

Pour $n = 2$, vérifie que le coloriage construit est bien un damier dans la couche du bas et un damier inversé dans la couche du haut.
