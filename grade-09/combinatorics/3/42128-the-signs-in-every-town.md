---
id: "42128"
title: "Les panneaux de chaque ville"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe, chemin, majoration, minimum, distance]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 115396 ; Всероссийская олимпиада по математике, 2008-2009, окружной этап, 11 класс, задача 06.4.11.1 (автор Мурашкин М.В.) ; l'énoncé original précise aussi que les routes ne se croisent qu'en des villes, ce qui n'intervient pas dans la preuve ; la condition « on peut aller de toute ville à toute autre » est explicitée"
  url: "https://problems.ru/view_problem_details_new.php?id=115396"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/115396.html"
---

## Statement

Dans un pays, certaines paires de villes sont reliées par des routes, et l'on peut aller de n'importe quelle ville à n'importe quelle autre. Dans chaque ville est installé un panneau qui indique la longueur minimale d'un itinéraire qui part de cette ville et passe par toutes les autres villes du pays. (Un itinéraire peut passer plusieurs fois par une même ville, et n'a pas besoin de revenir à son point de départ.)

Montrer que deux nombres affichés sur deux panneaux quelconques diffèrent au plus d'un facteur $\dfrac{3}{2}$ : le plus grand n'est jamais plus que $1{,}5$ fois le plus petit.

## Hints

1. Considérez le plus court de tous les itinéraires qui visitent toutes les villes (quelle que soit la ville de départ). Que valent les nombres sur les panneaux de son départ et de son arrivée ?
2. Soit $C$ une autre ville. Elle se trouve sur cet itinéraire. À quelle distance est-elle de l'une des extrémités, le long de cet itinéraire ?
3. Construisez un itinéraire de $C$ qui passe partout, en réutilisant l'itinéraire le plus court.

## Solution

Parmi tous les itinéraires qui visitent toutes les villes, choisissons-en un qui soit **le plus court possible**, $\ell$, de longueur $N$. Il commence dans une ville $A$ et se termine dans une ville $B$.

**Les panneaux en $A$ et $B$.** Le panneau de $A$ indique $N$ (aucun itinéraire ne peut être plus court que $\ell$, et $\ell$ part de $A$). En $B$, le trajet $\ell$ parcouru à l'envers est un itinéraire de longueur $N$ qui part de $B$ et visite tout ; le panneau de $B$ indique donc aussi $N$. Tous les autres panneaux indiquent **au moins $N$** (puisque $N$ est la plus petite longueur possible).

**Un autre panneau.** Soit $C$ une autre ville. Elle se trouve sur $\ell$ (qui visite toutes les villes). Le long de $\ell$, la partie qui va de $A$ à $C$ a une longueur $x$ et la partie qui va de $C$ à $B$ une longueur au plus $N - x$. L'une des deux parties a donc une longueur au plus égale à $\dfrac{N}{2}$ ; disons que c'est la partie de $A$ à $C$ (sinon on échange les rôles de $A$ et $B$ en inversant l'itinéraire).

Alors l'itinéraire suivant visite toutes les villes : on va de $C$ à $A$ en suivant $\ell$ à l'envers (longueur au plus $\dfrac{N}{2}$), puis on suit $\ell$ de $A$ jusqu'à $B$ (longueur $N$). Sa longueur est au plus $\dfrac{N}{2} + N = \dfrac{3N}{2}$. Le panneau de $C$ indique donc au plus $\dfrac{3N}{2}$.

**Conclusion.** Tous les nombres affichés sont dans l'intervalle $\left[N, \dfrac{3N}{2}\right]$. Le plus grand est donc au plus $\dfrac{3}{2}$ fois le plus petit. $\blacksquare$
