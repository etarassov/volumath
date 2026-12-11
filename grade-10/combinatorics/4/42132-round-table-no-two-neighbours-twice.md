---
id: "42132"
title: "Autour de la table : jamais deux fois voisins"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [construction, table-ronde, graphe, cycle, denombrement]
adapted_from: null
see_also: ["42114"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64639 ; журнал « Квант », 1992, № 9, задача М1363 (автор Жуков Г.)"
  url: "https://problems.ru/view_problem_details_new.php?id=64639"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/64639.html"
---

## Statement

Peut-on asseoir $2n + 1$ personnes autour d'une table ronde, $n$ fois de suite (en changeant les places), de façon que deux personnes ne soient jamais voisines plus d'une fois, dans les cas suivants :

a) $n = 5$ ;

b) $n = 4$ ;

c) $n$ est un entier naturel quelconque ?

## Hints

1. Comptez les paires de personnes, et les paires de voisins autour de la table à chaque repas. Que constate-t-on ?
2. Pour a), numérotez les $11$ personnes de $0$ à $10$ et essayez de les asseoir dans l'ordre $0, k, 2k, 3k, \ldots$ (restes modulo $11$).
3. Pour c), mettez une personne $O$ au même endroit à chaque repas, et placez les autres sur un cercle de $2n$ points ; prenez un « zigzag » $0, 1, -1, 2, -2, \ldots$ que vous décalez à chaque repas.

## Solution

**Un calcul préalable.** Il y a $\dfrac{(2n+1) \times 2n}{2} = n(2n+1)$ paires de personnes. À chaque repas, il y a $2n + 1$ paires de voisins ; sur $n$ repas, cela fait $n(2n + 1)$. Il faut donc que **chaque paire de personnes soit voisine exactement une fois**.

**a) Oui.** Numérotons les $11$ personnes $0, 1, \ldots, 10$ et travaillons « modulo $11$ ». Au repas $k$ (avec $k = 1, 2, 3, 4, 5$), on les place dans l'ordre $0, k, 2k, 3k, \ldots, 10k$ (en retirant $11$ autant de fois qu'il faut). Comme $11$ est premier, ces onze nombres sont distincts : on obtient bien un tour de table.

| repas $k$ | ordre autour de la table |
|---|---|
| $1$ | $0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10$ |
| $2$ | $0, 2, 4, 6, 8, 10, 1, 3, 5, 7, 9$ |
| $3$ | $0, 3, 6, 9, 1, 4, 7, 10, 2, 5, 8$ |
| $4$ | $0, 4, 8, 1, 5, 9, 2, 6, 10, 3, 7$ |
| $5$ | $0, 5, 10, 4, 9, 3, 8, 2, 7, 1, 6$ |

Au repas $k$, deux voisins ont des numéros qui diffèrent de $k$ ou de $-k$ (modulo $11$). Deux personnes $x$ et $y$ qui sont voisines à un repas vérifient donc $y - x \equiv \pm k \pmod{11}$ ; comme les nombres $1, 2, 3, 4, 5$ ont des « $\pm$ » tous différents modulo $11$, le repas $k$ est déterminé par la paire. De plus, à un même repas, les paires de voisins sont toutes différentes. Deux personnes ne sont donc jamais voisines deux fois.

**c) Oui, pour tout $n$ ; et b) est le cas $n = 4$.** Appelons $O$ une personne spéciale, et numérotons les $2n$ autres $0, 1, \ldots, 2n - 1$, modulo $2n$. On considère la liste « en zigzag »

$$P : \quad 0,\ 1,\ -1,\ 2,\ -2,\ \ldots,\ n - 1,\ -(n - 1),\ n$$

(on la note $p_0, p_1, \ldots, p_{2n-1}$, avec $p_{2k-1} = k$, $p_{2k} = -k$ et $p_{2n-1} = n$). Ces $2n$ nombres sont distincts modulo $2n$ : ce sont tous les restes. Au repas $r$ ($r = 0, 1, \ldots, n - 1$), on assoit autour de la table, dans cet ordre : $O$, puis $p_0 + r, p_1 + r, \ldots, p_{2n-1} + r$ (modulo $2n$).

Pour $n = 4$ cela donne :

| repas | ordre autour de la table |
|---|---|
| 1 | $O, 0, 1, 7, 2, 6, 3, 5, 4$ |
| 2 | $O, 1, 2, 0, 3, 7, 4, 6, 5$ |
| 3 | $O, 2, 3, 1, 4, 0, 5, 7, 6$ |
| 4 | $O, 3, 4, 2, 5, 1, 6, 0, 7$ |

On vérifie à la main que les $36$ paires de voisins sont différentes, ce qui donne b).

*Les voisins de $O$.* Aux repas $r = 0, 1, \ldots, n - 1$, $O$ est à côté de $r$ et de $n + r$. Ces $2n$ nombres sont tous les restes, chacun une seule fois : $O$ est voisin de chaque personne exactement une fois.

*Les autres paires.* On appelle *longueur* de deux personnes $x$ et $y$ le plus petit des deux nombres $t$ et $2n - t$, où $t$ est le reste de $y - x$ modulo $2n$ : c'est la distance si les $2n$ personnes sont rangées sur un cercle. Les écarts consécutifs dans $P$ sont $p_j - p_{j-1} = (-1)^{j+1} j$ pour $j = 1, \ldots, 2n - 1$. Le $j$-ème côté de $P$ (entre $p_{j-1}$ et $p_j$) a donc pour longueur $\min(j, 2n - j)$. Chaque longueur $\ell$ avec $1 \leqslant \ell \leqslant n - 1$ apparaît deux fois (pour $j = \ell$ et $j = 2n - \ell$) et la longueur $n$ une seule fois (pour $j = n$).

Le décalage de $n$ envoie le côté $j$ sur le côté $2n - j$ : en effet $p_i + n = p_{2n - 1 - i}$ pour tout $i$ (par exemple $p_0 + n = n = p_{2n-1}$ et $p_{2k-1} + n = k + n = -(n - k) = p_{2(n-k)}$). Donc, pour $\ell < n$, les deux côtés de longueur $\ell$ de $P$ sont de la forme $X$ et $X + n$ (le même couple décalé de $n$) ; en les décalant de $0, 1, \ldots, n - 1$ on obtient les couples $X + s$, pour tous les $s = 0, 1, \ldots, 2n - 1$, qui sont $2n$ couples **différents**. Pour $\ell = n$, le côté $\{a, a + n\}$ décalé de $r = 0, \ldots, n - 1$ donne $n$ couples différents. Aucun couple de personnes n'est donc répété d'un repas à l'autre, ni au sein d'un repas.

**Conclusion : la réponse est oui dans les trois cas.**
