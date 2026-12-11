---
id: "41662"
title: "Combien de triangles non isométriques dans un polygone régulier ?"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [denombrement, polygone-regulier, triangles, symetrie, arrondi, double-comptage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 58317 ; Прасолов В.В., «Задачи по планиметрии», МЦНМО, 2001, гл. 27, § 2, задача 27.011. Formule vérifiée par ordinateur pour n de 3 à 199"
  url: "https://problems.ru/view_problem_details_new.php?id=58317"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/58317.html"
---

## Statement

Montrer que le nombre de triangles deux à deux **non isométriques** dont les sommets sont des sommets d'un polygone régulier à $n$ côtés est l'entier le plus proche de $\dfrac{n^2}{12}$.

(Deux triangles sont isométriques s'ils ont les mêmes longueurs de côtés.)

## Hints

1. Essayez $n = 3, 4, 5, 6$ à la main et comparez avec $\frac{n^2}{12}$.
2. Fixez un sommet $A$ du polygone et comptez les triangles qui ont $A$ pour sommet. Combien y en a-t-il ?
3. Un triangle d'une classe d'isométrie contient-il toujours $A$ ? Combien de triangles de la classe contiennent $A$, selon que le triangle est équilatéral, isocèle ou scalène ?
4. Notez $N_1$, $N_2$, $N_3$ le nombre de classes de triangles équilatéraux, isocèles non équilatéraux, scalènes.

## Solution

Notons $N_1$, $N_2$, $N_3$ le nombre de classes d'isométrie de triangles **équilatéraux**, **isocèles non équilatéraux** et **scalènes** (tous côtés différents), et $N = N_1 + N_2 + N_3$.

**Un comptage de triangles passant par $A$.** Fixons un sommet $A$ du polygone. Les triangles dont $A$ est un sommet se choisissent en prenant deux autres sommets parmi les $n - 1$ restants : il y en a $\frac{(n-1)(n-2)}{2}$.

Chaque classe d'isométrie contient des triangles passant par $A$ (on tourne le polygone de façon qu'un sommet du triangle arrive en $A$). Plus précisément, d'un triangle on obtient un triangle passant par $A$ en envoyant l'un de ses trois sommets sur $A$ par une rotation, éventuellement suivie d'une symétrie d'axe $(OA)$ ($O$ centre du polygone) : cela fait $3 \times 2 = 6$ possibilités, qui donnent des triangles tous différents pour un triangle scalène, mais seulement $3$ triangles différents pour un triangle isocèle non équilatéral, et $1$ seul pour un équilatéral. Donc chaque classe contient $6$, $3$ ou $1$ triangle passant par $A$, et
$$\frac{(n-1)(n-2)}{2} = N_1 + 3N_2 + 6N_3 .$$

**Les classes équilatérales et isocèles.** Il y a une classe de triangle équilatéral si $3$ divise $n$, aucune sinon : $N_1 = 1 - c$ où $c = 0$ si $3 \mid n$, $c = 1$ sinon. Les triangles isocèles de sommet $A$ sont définis par la longueur des deux côtés égaux (les deux autres sommets symétriques par rapport à $(OA)$), et il y a $\left\lfloor \frac{n-1}{2} \right\rfloor$ longueurs possibles, ce qui est aussi le nombre de classes isocèles, équilatérales comprises :
$$N_1 + N_2 = \frac{n - 2 + d}{2}, \qquad d = 1 \text{ si } n \text{ est impair, } d = 0 \text{ si } n \text{ est pair.}$$

**Calcul.** On remarque que
$$12 N = 12(N_1 + N_2 + N_3) = 2(N_1 + 3N_2 + 6N_3) + 6(N_1 + N_2) + 4N_1 .$$
En remplaçant :
$$12 N = (n - 1)(n - 2) + 3(n - 2 + d) + 4(1 - c) = n^2 + 3d - 4c .$$
Comme $d$ et $c$ valent $0$ ou $1$, le nombre $3d - 4c$ est compris entre $-4$ et $3$, donc
$$\left| N - \frac{n^2}{12} \right| = \frac{|3d - 4c|}{12} \leq \frac{4}{12} < \frac{1}{2}.$$
L'entier $N$ est donc l'entier le plus proche de $\frac{n^2}{12}$. $\square$

*Vérification.* $n = 6$ : $\frac{36}{12} = 3$ triangles ($1\,1\,4$, $1\,2\,3$, $2\,2\,2$ en nombre d'arcs). $n = 7$ : $\frac{49}{12}$ vaut environ 4,08, soit $4$ triangles.
