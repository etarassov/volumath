---
id: "41915"
title: "Huit villes, au plus un arrêt"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, degre, construction, denombrement]
adapted_from: null
see_also: ["41775"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98089 ; Турнир городов, 12-й (1990/1991), весенний тур, основной вариант, 8-9 класс, задача 5 (le décompte des villes accessibles du corrigé, « au plus six », est trop large : « au plus quatre » suffit)"
  url: "https://problems.ru/view_problem_details_new.php?id=98089"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98089.html"
---

## Statement

Un royaume compte huit villes. Le roi veut construire un réseau de routes tel que :

- on peut aller de n'importe quelle ville à n'importe quelle autre en passant par **au plus une** ville intermédiaire ;
- de chaque ville partent **au plus $k$ routes**.

Pour quelles valeurs de $k$ est-ce possible ?

## Hints

1. Regarde ce qui se passe pour une seule ville $A$. Combien de villes peut-elle atteindre directement ? Et avec une ville intermédiaire ?
2. Essaie $k = 2$ : combien de villes $A$ peut-elle atteindre au plus ? Compare à $7$.
3. Pour $k = 3$, place huit villes sur un cercle. Quelles routes ajouter pour atteindre toutes les autres en deux étapes ?
4. Si c'est possible pour $k = 3$, c'est possible pour tout $k \geq 3$.

## Solution

**La réponse : c'est possible exactement pour $k \geq 3$.**

**Pour $k \leq 2$, c'est impossible.** Prenons une ville $A$. Elle est reliée directement à au plus deux villes. Chacune de ces deux villes a une route qui revient vers $A$, donc au plus une autre route : à partir de chacune, on atteint au plus une nouvelle ville. En tout, $A$ atteint, directement ou avec une ville intermédiaire, au plus
$$2 + 2 = 4$$
autres villes. Mais il faut atteindre les $7$ autres villes. C'est impossible (et si $k = 0$ ou $k = 1$, c'est encore pire).

**Pour $k = 3$, c'est possible.** Numérotons les villes de $1$ à $8$ et rangeons-les sur un cercle dans cet ordre. Construisons une route entre deux villes voisines sur le cercle, et une route entre deux villes diamétralement opposées : $1$ avec $5$, $2$ avec $6$, $3$ avec $7$, $4$ avec $8$. Chaque ville a bien exactement $3$ routes.

![Les huit villes sur un cercle : les côtés de l'octogone et les quatre grandes diagonales](41915-figure-1.svg)

Vérifions pour la ville $1$ : elle est reliée directement à $2$, $8$ et $5$. Avec une ville intermédiaire, elle atteint $3$ (par $2$), $7$ (par $8$), $4$ (par $5$) et $6$ (par $5$). Elle atteint donc les sept autres villes. La figure est inchangée quand on la fait tourner d'un huitième de tour : le même raisonnement vaut pour chaque ville.

**Pour $k \geq 3$**, le même réseau convient, puisque chaque ville a exactement $3$ routes, ce qui est au plus $k$.

**Conclusion.** Le roi peut construire ce réseau si et seulement si $k \geq 3$.

## Going further

Avec $10$ villes et au plus $3$ routes par ville, peut-on y arriver ? (Le célèbre graphe de Petersen répond.) Montre déjà qu'il est impossible d'en mettre plus de $10$ : une ville atteint au plus $3 + 3 \times 2 = 9$ autres villes.
