---
id: "42136"
title: "Répartir des composants sur des cartes"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 45
tags: [graphe, arbre, denombrement, principe-multiplicatif, connexite, coloriage]
adapted_from: null
see_also: ["42117"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67474 ; Турнир им. Ломоносова, 2025, задача 7 (автор Антропов А.)"
  url: "https://problems.ru/view_problem_details_new.php?id=67474"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/67474.html"
---

## Statement

Sur une puce électronique se trouvent $2025$ composants différents, dont certaines paires sont reliées par des fils. On veut répartir les composants sur $n$ cartes de façon que deux composants reliés par un fil ne soient jamais sur la même carte.

On a compté que, avec seulement deux cartes, il y a $2$ façons de les répartir, et qu'avec $2025$ cartes il y en a $2025 \cdot 2024^{2024}$.

Combien y a-t-il de fils sur la puce ?

(Les composants et les cartes sont tous différents ; certaines cartes peuvent rester vides ; deux répartitions sont différentes si un composant au moins n'est pas sur la même carte dans les deux.)

## Hints

1. Dessinez un point par composant et un trait par fil. Avec deux cartes, que se passe-t-il pour un composant et ceux qui lui sont reliés ? Que dire du dessin si le nombre de répartitions est exactement $2$ ?
2. Comptez les répartitions sur $2025$ cartes en plaçant les composants un par un, chaque nouveau composant étant relié à l'un des précédents.
3. Quand ce nombre est-il au maximum ? Que se passe-t-il si un nouveau composant est relié à deux composants déjà placés ?

## Solution

Dessinons un point par composant et un trait par fil : on obtient un dessin à $2025$ points.

**Le dessin est d'un seul tenant.** Avec deux cartes, une répartition valable est entièrement déterminée par la carte du premier point de chaque morceau du dessin : les points reliés à lui sont forcément sur l'autre carte, et ainsi de suite. Chaque morceau a donc $0$ ou $2$ façons d'être placé. Avec $m$ morceaux, il y a $0$ ou $2^m$ répartitions. Comme il y en a exactement $2$, il y a $m = 1$ morceau : **le dessin est d'un seul tenant**.

**Un majorant.** Rangeons les composants dans un ordre $v_1, v_2, \ldots, v_{2025}$ tel que chaque $v_k$ (pour $k \geqslant 2$) soit relié à au moins un des précédents (c'est possible puisque le dessin est d'un seul tenant : on part d'un point et on ajoute à chaque fois un point voisin de ceux déjà choisis). Notons $N_k$ le nombre de façons de répartir $v_1, \ldots, v_k$ correctement sur les $2025$ cartes. On a $N_1 = 2025$.

Pour étendre une répartition de $v_1, \ldots, v_k$ au composant $v_{k+1}$, il faut éviter la carte de chacun de ses voisins déjà placés. Il en a au moins un : il reste **au plus $2024$ cartes** possibles. Donc $N_{k+1} \leqslant 2024 N_k$, et

$$N_{2025} \leqslant 2025 \cdot 2024^{2024}.$$

**Le cas d'égalité.** Ce nombre est justement celui qu'on a compté : l'égalité est atteinte. Elle impose $N_{k+1} = 2024 N_k$ à chaque étape, donc **chaque $v_{k+1}$ a exactement un voisin parmi les composants déjà placés**. En effet, supposons que $v_{k+1}$ ait deux voisins $u$ et $w$ déjà placés. Parmi les $2025$ cartes, seules $k \leqslant 2024$ sont occupées : il reste une carte vide. Dans une répartition valable de $v_1, \ldots, v_k$ où $u$ et $w$ seraient sur la même carte, on déplace $u$ vers une carte vide : on obtient une répartition valable (rien n'est relié à $u$ sur sa nouvelle carte, vide). Il existe donc une répartition de $v_1, \ldots, v_k$ où $u$ et $w$ sont sur deux cartes différentes ; pour elle, $v_{k+1}$ n'a plus que $2023$ cartes possibles. Alors $N_{k+1} \leqslant 2024 N_k - 1 < 2024 N_k$, et on n'aurait pas l'égalité à la fin.

**Le nombre de fils.** Chaque fil est compté une fois, quand on place son deuxième bout. Le composant $v_1$ n'en apporte aucun, et chacun des $2024$ autres composants apporte exactement un fil. Il y a donc

$$2024 \text{ fils.}$$

(Ce cas existe : par exemple $2025$ composants reliés en ligne par $2024$ fils. Avec deux cartes, la répartition est déterminée par la carte du premier composant : $2$ façons ; avec $2025$ cartes, on trouve bien $2025 \cdot 2024^{2024}$.)

**Il y a $2024$ fils.**
