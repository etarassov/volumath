---
id: "42221"
title: "Mille neuf cent quatre-vingt-treize villes et au plus soixante-deux changements"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, connexite, principe-des-tiroirs, plus-court-chemin, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109536 ; олимпиада Название Всероссийская олимпиада по математике год Год 1993 Этап Вариант 4 класс Класс 11 задача Номер 93.4.11.8"
  url: "https://problems.ru/view_problem_details_new.php?id=109536"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/109536.html"
---
## Statement

Un pays compte $1993$ villes, et de chaque ville partent au moins $93$ routes (une route relie deux villes, et on peut la parcourir dans les deux sens). On sait que de chaque ville on peut aller à n'importe quelle autre en suivant les routes.

Montrer qu'on peut toujours le faire en changeant de route **au plus $62$ fois** (c'est-à-dire en empruntant au plus $63$ routes).

## Hints

1. Fixe deux villes $A$ et $B$ et suppose qu'il faille emprunter au moins $64$ routes pour aller de $A$ à $B$. Range les villes par « distance » à $A$ : $A$ seule, puis celles à une route, puis celles à deux routes, etc.
2. Combien de ces groupes (appelés couches) existe-t-il au moins, jusqu'à $B$ ?
3. Une ville d'une couche n'a de routes que vers sa propre couche, la précédente ou la suivante. Regroupe les couches trois par trois.
4. Compte le nombre de villes d'un paquet de trois couches consécutives en regardant les routes d'une ville de la couche du milieu.

## Solution

Supposons, par l'absurde, qu'il existe deux villes $A$ et $B$ telles qu'il faille emprunter au moins $64$ routes pour aller de $A$ à $B$ (c'est-à-dire changer de route plus de $62$ fois).

**Les couches.** Rangeons les villes en couches : la couche $0$ est formée de $A$ seule ; la couche $k$ est formée des villes qu'on peut atteindre depuis $A$ en $k$ routes, mais pas en moins de $k$ routes. Comme $B$ est à au moins $64$ routes de $A$, il y a au moins les couches $0, 1, \ldots, 64$, soit au moins $65$ couches. Une ville de la couche $k$ n'est reliée directement qu'à des villes des couches $k-1$, $k$ ou $k+1$ (une route vers une couche plus éloignée raccourcirait le trajet).

**Paquets de trois couches.** Pour $j = 0, 1, \ldots, 21$, formons le paquet $P_j$ des couches $3j$, $3j+1$ et $3j+2$ (ou seulement des deux premières si la couche $3j+2$ n'existe pas). Il y a $22$ paquets, et ils contiennent des villes différentes.

Dans chaque paquet $P_j$, prenons une ville $V$ de la couche $3j + 1$. Cette couche existe car $3 \times 21 + 1 = 64$. Les au moins $93$ routes qui partent de $V$ mènent toutes à des villes des couches $3j$, $3j + 1$ ou $3j + 2$, donc du paquet $P_j$. Le paquet contient donc $V$ et au moins $93$ autres villes : au moins $94$ villes.

**Conclusion par le décompte.** Les $22$ paquets sont disjoints, donc le pays compte au moins $22 \times 94 = 2068$ villes. Or il n'en compte que $1993$ : contradiction.

Ainsi, deux villes quelconques sont toujours reliées par un trajet d'au plus $63$ routes, c'est-à-dire avec au plus $62$ changements.
