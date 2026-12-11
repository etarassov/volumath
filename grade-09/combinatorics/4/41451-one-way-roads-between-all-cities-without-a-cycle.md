---
id: "41451"
title: "Des routes à sens unique sans retour possible"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, tournoi, permutations, bijection, ordre, denombrement]
adapted_from: null
see_also: ["42215", "41838", "42235", "42108", "42130"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97804 ; журнал «Квант», 1983, № 8"
  url: "https://problems.ru/view_problem_details_new.php?id=97804"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/97804.html"
---

## Statement

Dans un pays, $N$ villes sont reliées deux à deux par une route. Les routes ne se croisent qu'en des villes : là où deux routes se croisent ailleurs, l'une passe au-dessus de l'autre sur un pont.

Un sorcier rend toutes les routes à sens unique, de façon que, **lorsqu'on peut quitter une ville, on ne puisse jamais y revenir** (il n'y a aucun circuit fermé).

Montrer que :

a) le sorcier peut le faire ;

b) il existe une ville d'où l'on peut atteindre toutes les autres, et une ville que l'on ne peut pas quitter ;

c) il existe un unique itinéraire qui passe une fois par chacune des villes ;

d) le sorcier peut mener son projet de $N!$ façons.

## Hints

1. a) Numérote les villes et oriente chaque route de la ville de plus petit numéro vers celle de plus grand numéro.
2. b) Si l'on part d'une ville et qu'on remonte les routes à l'envers, que se passe-t-il si l'on ne s'arrête jamais ? Une ville où aucune route n'arrive existe toujours.
3. Retire cette ville de départ et recommence avec les $N - 1$ villes qui restent : tu obtiens un classement des villes.
4. d) Associe à chaque orientation le classement des villes dont tu as montré l'existence.

## Solution

**Un classement de départ.** Soit une orientation sans circuit. Il existe une ville $V$ où aucune route n'arrive : sinon, on partirait d'une ville quelconque et on remonterait une route qui y arrive, puis une autre qui arrive dans la ville précédente, etc. Comme il n'y a que $N$ villes, on repasserait par une ville déjà vue après au plus $N$ étapes, ce qui fournirait un circuit fermé. Contradiction.

Cette ville $V$ est reliée à chaque autre ville et aucune route n'y arrive : **toutes ses routes sortent**. On la nomme $v_1$. Retirons-la : les $N - 1$ villes restantes sont encore reliées deux à deux, toujours sans circuit. On recommence : il existe une ville $v_2$ dont toutes les routes vers les villes restantes sortent, etc. On obtient un classement $v_1, v_2, \ldots, v_N$ avec :

> pour $i < j$, la route entre $v_i$ et $v_j$ va de $v_i$ vers $v_j$.

a) Réciproquement, pour n'importe quel classement des villes, orienter chaque route vers la ville de plus grand rang convient : en suivant des routes, le rang augmente toujours, donc on ne peut jamais revenir à une ville déjà quittée. Le sorcier peut donc le faire.

b) La ville $v_1$ envoie une route directement vers chacune des autres ; la ville $v_N$ n'a que des routes qui arrivent, on ne peut donc pas la quitter.

c) Le trajet $v_1 \to v_2 \to \cdots \to v_N$ passe par toutes les villes. Il est unique : un itinéraire qui passe une fois par chaque ville est une suite de villes dont les rangs augmentent à chaque étape, donc, comme il y a $N$ villes et $N$ rangs, il passe par $v_1, v_2, \ldots, v_N$ dans cet ordre.

d) À chaque orientation sans circuit correspond un classement des villes : l'ordre de l'itinéraire de c). Deux orientations différentes donnent deux classements différents (un classement détermine les sens de toutes les routes). Et d'après a), tout classement s'obtient. Il y a donc autant d'orientations que de classements des $N$ villes, c'est-à-dire que de permutations :
$$N! \text{ façons.}$$
