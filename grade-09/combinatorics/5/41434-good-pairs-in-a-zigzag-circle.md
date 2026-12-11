---
id: "41434"
title: "Les bonnes paires d'un cercle en zigzag"
grade: 9
theme: combinatorics
difficulty: 5
duration_min: 45
tags: [permutations, cercle, construction, minimum, disjonction-de-cas]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109814 ; Всероссийская олимпиада по математике, 2004, окружной этап, 9 класс, задача 04.5.9.7 (автор А. Смирнов)"
  url: "https://problems.ru/view_problem_details_new.php?id=109814"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109814.html"
---

## Statement

Les nombres de $1$ à $100$ sont placés autour d'un cercle de façon que chaque nombre soit **soit plus grand que ses deux voisins, soit plus petit que ses deux voisins**.

Une paire de nombres voisins est dite **bonne** si, quand on retire ces deux nombres du cercle (et qu'on resserre le cercle), les $98$ nombres restants ont encore la même propriété.

Quel est le plus petit nombre possible de bonnes paires ?

## Hints

1. Les nombres alternent : un « sommet » (plus grand que ses voisins), un « creux », un sommet, etc. Prends cinq nombres consécutifs $a_1 > a_2 < a_3 > a_4 < a_5$. Quand la paire $(a_3, a_4)$ est-elle bonne ?
2. Montre que, de deux paires qui se chevauchent, au moins une est bonne. Combien de bonnes paires au moins, alors ?
3. Pour gagner une paire de plus, regarde les paires proches du nombre $100$.
4. Pour l'exemple, pars de $1, 2, 3, \ldots, 100$ et échange $2$ et $3$, $4$ et $5$, etc.

## Solution

Autour du cercle, les sommets (plus grands que leurs deux voisins) et les creux (plus petits) alternent. Il y a $100$ paires de voisins.

**Quand une paire est-elle bonne ?** Prenons cinq nombres consécutifs, et supposons (le cas inverse est symétrique) que
$$a_1 > a_2 < a_3 > a_4 < a_5,$$
donc $a_2$ et $a_4$ sont des creux, $a_3$ et $a_5$ des sommets, et $a_5 > a_6$.

Retirons $a_3$ et $a_4$. Alors $a_2$ et $a_5$ deviennent voisins. Le creux $a_2$ a toujours $a_1$ comme autre voisin, avec $a_1 > a_2$ ; le sommet $a_5$ a toujours $a_6$ avec $a_5 > a_6$. Les autres nombres ne voient aucun changement. La paire $(a_3, a_4)$ est donc bonne exactement quand $a_2 < a_5$.

De même, la paire $(a_2, a_3)$ est bonne exactement quand $a_1 > a_4$.

**De deux paires qui se chevauchent, l'une est bonne.** Si $(a_3, a_4)$ n'est pas bonne, alors $a_2 > a_5$, et donc
$$a_1 > a_2 > a_5 > a_4,$$
d'où $a_1 > a_4$ : la paire $(a_2, a_3)$ est bonne.

Ainsi, deux paires voisines (qui partagent un nombre) ne sont jamais mauvaises toutes les deux. Sur les $100$ paires disposées en cercle, les mauvaises ne sont jamais côte à côte, donc il y en a au plus $50$, et **il y a au moins $50$ bonnes paires**. Il y en a exactement $50$ seulement si bonnes et mauvaises alternent tout autour du cercle.

**Il y en a au moins $51$.** Le nombre $100$ est un sommet. Écrivons ses voisins : $\ldots, b_2, b_1, 100, c_1, c_2, c_3, \ldots$

- Avec $a_1 = 100$, $a_2 = c_1$, $a_3 = c_2$, $a_4 = c_3$, la paire $(c_1, c_2)$ est bonne exactement quand $100 > c_3$ : c'est vrai.
- Avec $a_5 = 100$, $a_4 = b_1$, $a_3 = b_2$, $a_2 = b_3$, la paire $(b_2, b_1)$ est bonne exactement quand $b_3 < 100$ : c'est vrai aussi.

Regardons les quatre paires consécutives
$$(b_2, b_1), \quad (b_1, 100), \quad (100, c_1), \quad (c_1, c_2).$$
La première et la dernière sont bonnes. Si bonnes et mauvaises alternaient, la première et la quatrième, séparées par trois pas, seraient de natures différentes. C'est impossible, donc il n'y a pas alternance, et il y a au moins $51$ bonnes paires.

**Un exemple avec $51$ bonnes paires.** Partons de $1, 2, 3, \ldots, 100$ et échangeons $2$ et $3$, $4$ et $5$, …, $98$ et $99$ :
$$1, 3, 2, 5, 4, 7, 6, \ldots, 99, 98, 100.$$
Chaque nombre est bien un sommet ou un creux. Avec la règle établie, on vérifie que les bonnes paires sont exactement $(1, 3)$, $(3, 2)$, $(5, 4)$, $(7, 6)$, …, $(99, 98)$ et $(98, 100)$, soit $2 + 48 + 1 = 51$ paires.

**Réponse : $51$ bonnes paires au minimum.**
