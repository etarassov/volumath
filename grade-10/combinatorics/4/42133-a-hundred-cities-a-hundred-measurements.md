---
id: "42133"
title: "Cent villes, cent mesures"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, arbre, chemin, distance, parcours]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 66597 ; Московская математическая олимпиада, 84-я, 2021, 11 класс, задача 4 (автор Бородин П.А.)"
  url: "https://problems.ru/view_problem_details_new.php?id=66597"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/66597.html"
---

## Statement

Dans un pays, $100$ villes sont reliées par un réseau de routes tel que, pour aller d'une ville à une autre, il n'existe qu'une seule façon de rouler sans faire demi-tour. Le plan du réseau est connu. Les bifurcations et les carrefours ne sont pas forcément des villes, mais chaque route sans issue (cul-de-sac) se termine par une ville.

Un GPS peut mesurer la longueur du trajet entre deux villes quelconques. Peut-on, en au plus $100$ mesures, être sûr de connaître la longueur totale du réseau de routes ?

## Hints

1. Dessinez un tel réseau. Quelle forme a-t-il ? Y a-t-il des boucles ? Quelles sont les villes situées aux bouts des culs-de-sac ?
2. Imaginez que vous longez le réseau comme un mur, en gardant la main droite sur lui. Combien de fois longez-vous chaque route avant de revenir au départ ?
3. Quelles mesures faut-il faire pour que la somme des mesures soit la longueur de ce « tour du réseau » ?

## Solution

**Oui.**

**La forme du réseau.** Il n'y a qu'une seule façon de rouler d'une ville à une autre sans demi-tour : le réseau est d'un seul tenant et n'a pas de boucle (une boucle donnerait deux trajets différents, en la parcourant dans un sens ou dans l'autre). C'est un **arbre** dessiné dans le plan. Ses bouts sont les culs-de-sac, et chacun se termine par une ville : notons $L_1, L_2, \ldots, L_k$ ces villes des bouts. Comme il y a $100$ villes en tout, $k \leqslant 100$.

**Le tour du réseau.** Partons de $L_1$ et marchons en laissant le réseau toujours sur notre droite, comme on suit un mur avec la main droite : à chaque bifurcation on prend la route la plus à droite (on ne fait demi-tour que dans un cul-de-sac). On longe ainsi chaque route sur ses deux côtés, une fois chacun, avant de revenir à $L_1$ : **chaque route est parcourue exactement deux fois**, une fois dans chaque sens. La longueur totale de ce tour est donc $2L$, où $L$ est la longueur totale du réseau.

Pendant ce tour, on rencontre les villes des bouts dans un certain ordre $L_1, L_2, \ldots, L_k$, puis on revient à $L_1$. Entre deux bouts consécutifs, on ne fait jamais demi-tour : le trajet parcouru est donc **le** trajet sans demi-tour entre ces deux villes, dont le GPS mesure la longueur.

**Les mesures.** On mesure les $k$ distances $d(L_1, L_2), d(L_2, L_3), \ldots, d(L_{k-1}, L_k), d(L_k, L_1)$ (au plus $100$ mesures). Leur somme est la longueur du tour, soit $2L$. On connaît donc la longueur totale $L$ du réseau : c'est la moitié de la somme des mesures.
