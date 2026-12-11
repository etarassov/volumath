---
id: "42141"
title: "Un arbre avec des nombres aux sommets"
grade: 11
theme: algebra
difficulty: 4
duration_min: 45
tags: [graphe, arbre, inegalite, cauchy-schwarz, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109782 ; Всероссийская олимпиада по математике, 2003, окружной этап, 10 класс, задача 03.5.10.3 (автор Дольников В.Л.)"
  url: "https://problems.ru/view_problem_details_new.php?id=109782"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/109782.html"
---

## Statement

Un **arbre** est un ensemble de $n$ points, reliés par des segments de façon que l'on puisse aller de n'importe quel point à n'importe quel autre, et sans boucle (il y a donc exactement $n - 1$ segments).

Soit un arbre à $n$ points, avec $n \geqslant 2$. On écrit à chaque point $i$ un nombre réel $x_i$, et sur chaque segment on écrit **le produit** des deux nombres écrits à ses extrémités. Soit $S$ la somme des nombres écrits sur les segments.

Montrer que
$$\sqrt{n - 1}\,\bigl(x_1^2 + x_2^2 + \cdots + x_n^2\bigr) \geqslant 2S .$$

## Hints

1. Calculez $S$ pour un arbre en « étoile » : un point central relié à tous les autres.
2. Pour une étoile, utilisez l'inégalité de Cauchy–Schwarz pour majorer $S$.
3. Pour un arbre quelconque, essayez de le transformer en étoile sans diminuer $S$ : détachez un point relié à un seul autre et rattachez-le au point qui porte le plus grand nombre.

## Solution

**Étape 1 : on peut supposer tous les $x_i$ positifs ou nuls.** Si l'on remplace chaque $x_i$ par $|x_i|$, la somme des carrés ne change pas, et chaque produit $x_i x_j$ est remplacé par $|x_i||x_j| \geqslant x_i x_j$ : la somme $S$ n'a pas diminué. Il suffit donc de prouver l'inégalité pour des nombres positifs ou nuls.

**Étape 2 : on transforme l'arbre en étoile sans diminuer $S$.** Renumérotons les points de sorte que $x_1$ soit le plus grand des nombres. Tant qu'il existe un point $i \neq 1$ relié à un seul segment, dont l'autre bout est un point $j \neq 1$, on **détache** ce segment de $j$ et on le **rattache** à $1$. Les nombres écrits aux points ne changent pas. Le dessin reste un arbre (il a toujours $n - 1$ segments et on peut toujours aller d'un point à un autre). La somme $S$ varie de
$$x_i x_1 - x_i x_j = x_i (x_1 - x_j) \geqslant 0,$$
elle ne diminue pas. À chaque opération, le nombre de segments qui partent du point $1$ augmente : après un nombre fini d'opérations, on ne peut plus continuer.

À ce moment-là, **le point $1$ est relié à tous les autres.** En effet, supposons qu'un point ne soit pas relié à $1$, et prenons le point $u$ le plus éloigné de $1$ (en nombre de segments à parcourir) : sa distance à $1$ est au moins $2$. Le point $u$ n'est relié qu'à un seul segment (un point voisin plus éloigné n'existe pas, et il y a une seule route qui mène à $1$), dont l'autre bout est un point différent de $1$ : on pourrait encore faire une opération, contradiction.

**Étape 3 : le cas de l'étoile.** Pour l'étoile centrée en $1$,
$$S = x_1 (x_2 + x_3 + \cdots + x_n) .$$
D'après l'inégalité de Cauchy–Schwarz (ou l'inégalité entre moyennes arithmétique et quadratique), $(x_2 + \cdots + x_n)^2 \leqslant (n - 1)(x_2^2 + \cdots + x_n^2)$, donc avec $T = \sqrt{x_2^2 + \cdots + x_n^2}$,
$$S \leqslant x_1 \sqrt{n - 1}\; T .$$
Or $2 x_1 T \leqslant x_1^2 + T^2 = x_1^2 + x_2^2 + \cdots + x_n^2$. Donc
$$2S \leqslant \sqrt{n - 1}\,\cdot 2 x_1 T \leqslant \sqrt{n - 1}\,\bigl(x_1^2 + x_2^2 + \cdots + x_n^2\bigr).$$

Comme $S$ n'avait pas diminué pendant les transformations, l'inégalité est vraie pour l'arbre de départ. $\blacksquare$
