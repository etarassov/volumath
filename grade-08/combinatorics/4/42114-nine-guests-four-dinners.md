---
id: "42114"
title: "Neuf convives, quatre repas"
grade: 8
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [construction, table-ronde, graphe, denombrement]
adapted_from: null
see_also: ["42132"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79610 ; Московская математическая олимпиада, 55-я, 1992, 8 класс, задача 6"
  url: "https://problems.ru/view_problem_details_new.php?id=79610"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/79610.html"
---

## Statement

Neuf personnes dînent ensemble quatre soirs de suite. Chaque soir, elles s'assoient autour d'une table ronde.

Peut-on les placer de sorte que deux personnes ne soient jamais voisines plus d'une fois ?

## Hints

1. Combien y a-t-il de paires de personnes parmi les $9$ ? Combien de paires de voisins y a-t-il autour de la table un soir donné ?
2. Il va donc falloir que **toutes** les paires possibles soient voisines exactement une fois. Aucune place n'est à gaspiller.
3. Mettez une personne $I$ à une place fixe, à chaque repas. Pour les $8$ autres, cherchez une disposition en ligne qui se décale d'un cran chaque soir.

## Solution

**Un calcul préalable.** Il y a $\dfrac{9 \times 8}{2} = 36$ paires de personnes. Autour de la table, un soir, il y a $9$ paires de voisins. Sur $4$ soirs, cela fait $4 \times 9 = 36$ paires de voisins. Il faut donc que **chacune des $36$ paires soit voisine exactement une fois** : c'est une condition très serrée, mais elle n'est pas impossible.

**Oui, c'est possible.** Appelons les personnes $A, B, C, D, E, F, G, H, I$. Voici les places, en suivant la table dans le sens des aiguilles d'une montre (la dernière personne de chaque ligne est voisine de la première) :

| repas | ordre autour de la table |
|---|---|
| 1 | $I, A, B, H, C, G, D, F, E$ |
| 2 | $I, B, C, A, D, H, E, G, F$ |
| 3 | $I, C, D, B, E, A, F, H, G$ |
| 4 | $I, D, E, C, F, B, G, A, H$ |

Vérifions que personne n'a deux fois le même voisin. Voici, pour chaque personne, ses deux voisins à chaque repas :

| personne | repas 1 | repas 2 | repas 3 | repas 4 |
|---|---|---|---|---|
| $A$ | $B$ et $I$ | $C$ et $D$ | $E$ et $F$ | $G$ et $H$ |
| $B$ | $A$ et $H$ | $C$ et $I$ | $D$ et $E$ | $F$ et $G$ |
| $C$ | $G$ et $H$ | $A$ et $B$ | $D$ et $I$ | $E$ et $F$ |
| $D$ | $F$ et $G$ | $A$ et $H$ | $B$ et $C$ | $E$ et $I$ |
| $E$ | $F$ et $I$ | $G$ et $H$ | $A$ et $B$ | $C$ et $D$ |
| $F$ | $D$ et $E$ | $G$ et $I$ | $A$ et $H$ | $B$ et $C$ |
| $G$ | $C$ et $D$ | $E$ et $F$ | $H$ et $I$ | $A$ et $B$ |
| $H$ | $B$ et $C$ | $D$ et $E$ | $F$ et $G$ | $A$ et $I$ |
| $I$ | $A$ et $E$ | $B$ et $F$ | $C$ et $G$ | $D$ et $H$ |

Pour chaque personne, les huit voisins sont tous différents : ce sont exactement les huit autres personnes. Deux personnes ne sont donc jamais voisines plus d'une fois.

**Comment trouver cette solution ?** On place $I$ au même endroit chaque soir, et on écrit les huit autres lettres en ligne : $A, B, H, C, G, D, F, E$. Le repas suivant s'obtient en remplaçant chaque lettre par la suivante dans l'alphabet ($H$ devient $A$) : $B, C, A, D, H, E, G, F$, et ainsi de suite. La ligne de départ est en « zigzag » : on avance de $1$ cran, on recule de $2$, on avance de $3$, etc., si bien que tous les écarts possibles entre deux lettres voisines apparaissent une fois.
