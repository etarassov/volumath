---
id: "41931"
title: "Avion ou train : l'un des deux réseaux dessert tout le pays"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, connexite, raisonnement-par-l-absurde, disjonction-de-cas, reformulation]
adapted_from: null
see_also: ["8118", "7708", "8708"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30814 ; книга Генкин С.А., Итенберг И.В., Фомин Д.В. «Ленинградские математические кружки» (1994), гл. 13 «Графы-2», задача 36 (le corrigé de la partie г) est abrégé ; la preuve donnée ici est reconstruite)"
  url: "https://problems.ru/view_problem_details_new.php?id=30814"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30814.html"
---

## Statement

Dans un pays, deux villes quelconques sont reliées **soit** par une ligne aérienne, **soit** par une ligne de chemin de fer, mais jamais par les deux. Montrer que :

a) l'un des deux moyens de transport permet, à lui seul, d'aller de n'importe quelle ville à n'importe quelle autre (avec correspondances) ;

b) pour chaque ville $X$, l'un des deux moyens de transport permet d'aller de $X$ à n'importe quelle autre ville en au plus **deux** liaisons (au plus une correspondance) ;

c) l'un des deux moyens de transport permet, à lui seul, d'aller de n'importe quelle ville à n'importe quelle autre en au plus **trois** liaisons (au plus deux correspondances).

## Hints

1. Pour a), suppose qu'on ne puisse pas aller de la ville $A$ à la ville $B$ en train. Considère l'ensemble $M$ de toutes les villes qu'on peut atteindre depuis $A$ en train, et l'ensemble $N$ des autres. Qui est relié à qui par avion ?
2. Pour b), suppose que ni l'avion ni le train ne conviennent : il y a une ville $A$ qu'on n'atteint pas en deux liaisons d'avion depuis $X$, et une ville $B$ qu'on n'atteint pas en deux liaisons de train. Comment $X$ est-elle reliée à $A$ ? À $B$ ?
3. Pour c), regarde d'abord le cas où l'avion ne relie pas toutes les villes entre elles : alors le train doit pouvoir le faire en deux liaisons.
4. Pour c) encore, si l'avion relie toutes les villes mais qu'il y a deux villes $A$ et $B$ à plus de trois liaisons l'une de l'autre, classe les villes selon leur distance en avion à $A$ : $0, 1, 2, 3, \ldots$. Qui est relié en train à qui ?

## Solution

**a)** Supposons qu'on ne puisse pas aller en train d'une ville $A$ à une ville $B$. Soit $M$ l'ensemble des villes qu'on peut atteindre en train depuis $A$, $A$ compris, et $N$ l'ensemble des autres villes ; $B$ est dans $N$. Aucune ligne de train ne relie une ville de $M$ à une ville de $N$ (sinon cette ville de $N$ serait atteignable). Toute ville de $M$ est donc reliée à toute ville de $N$ par avion.

Montrons qu'on peut aller en avion de n'importe quelle ville à n'importe quelle autre.
- Si l'une est dans $M$ et l'autre dans $N$ : une ligne aérienne les relie directement.
- Si les deux sont dans $M$ : on passe par une ville de $N$ (il y en a, $B$), qui est reliée aux deux par avion.
- Si les deux sont dans $N$ : on passe par une ville de $M$ (il y en a, $A$), qui est reliée aux deux par avion.

**b)** Supposons le contraire pour une ville $X$ : il existe une ville $A$ qu'on n'atteint pas depuis $X$ en au plus deux vols, et une ville $B$ qu'on n'atteint pas depuis $X$ en au plus deux trajets de train. Alors $X$ et $A$ ne sont pas reliées par avion (sinon un vol suffirait), donc elles sont reliées par **train**. De même $X$ et $B$ sont reliées par **avion**. Les villes $A$ et $B$ sont différentes (la même ville ne peut pas être reliée à $X$ à la fois par avion et par train), et il y a deux cas.

- Si $A$ et $B$ sont reliées par avion : on va de $X$ à $A$ en avion en passant par $B$ ($X \to B \to A$, deux vols) : contradiction.
- Si $A$ et $B$ sont reliées par train : on va de $X$ à $B$ en train en passant par $A$ ($X \to A \to B$) : contradiction.

**c)** Si l'avion convient, c'est fini. Supposons donc qu'il ne convienne pas : il existe deux villes $A$ et $B$ qu'on ne relie pas en trois vols au plus. Montrons que **le train** relie alors deux villes quelconques en au plus deux trajets.

*Cas 1 : on ne peut pas aller de $A$ à $B$ en avion, du tout.* Regroupons les villes en groupes de villes qui peuvent s'atteindre entre elles en avion. Deux villes de groupes différents ne sont pas reliées par avion : elles le sont par train. Pour deux villes $x$ et $y$ : si elles sont dans des groupes différents, un trajet de train les relie directement ; si elles sont dans le même groupe, on prend une ville $z$ d'un autre groupe (il y en a une, car $A$ et $B$ sont dans des groupes différents) : $x$ et $y$ sont reliées toutes les deux à $z$ par train, donc $x \to z \to y$ en deux trajets.

*Cas 2 : on peut aller de $A$ à $B$ en avion, mais en au moins quatre vols.* Rangeons les villes en couches selon leur distance en avion à $A$ : la couche $0$ est $\{A\}$, la couche $1$ contient les villes qui sont à un vol de $A$, la couche $2$ celles à deux vols minimum, etc. Les couches $0, 1, 2, 3$ ne sont pas vides, et il y a au moins une ville dans une couche d'indice $4$ ou plus (la ville $B$ est à une distance d'au moins $4$). Deux villes dont les couches diffèrent d'au moins $2$ ne sont **pas** reliées par avion (un vol relie des villes de couches qui diffèrent d'au plus $1$) : elles sont reliées par train.

Soient $x$ dans la couche $i$ et $y$ dans la couche $j$, avec $i \leq j$. Il faut relier $x$ et $y$ par train en au plus deux trajets.

- Si $j - i \geq 2$ : un trajet direct.
- Si $i \geq 2$ : $A$ est dans la couche $0$, qui diffère d'au moins $2$ de $i$ et de $j$ : $x \to A \to y$.
- Sinon $i \leq 1$ et $j \leq i + 1 \leq 2$. Si $(i, j)$ vaut $(0, 1)$ ou $(1, 1)$, on prend une ville $z$ de la couche $3$ : elle diffère d'au moins $2$ de $0$ et de $1$ ; $x \to z \to y$. Si $(i, j) = (1, 2)$, on prend une ville $z$ d'une couche d'indice au moins $4$ : elle diffère d'au moins $3$ de $1$ et d'au moins $2$ de $2$ ; $x \to z \to y$. Si $(i, j) = (0, 0)$, $x = y = A$.

Dans les deux cas, le train relie deux villes quelconques en au plus deux trajets, donc en au plus trois liaisons.

**Conclusion.** Pour les trois questions, au moins un des deux moyens de transport convient.

## Going further

Trouve un pays de $4$ villes où ni l'avion ni le train ne relie toutes les paires de villes en au plus **deux** liaisons. (Pars de quatre villes $A$, $B$, $C$, $D$ reliées par avion en chaîne : $A$-$B$, $B$-$C$, $C$-$D$.)
