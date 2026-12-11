---
id: "41339"
title: "Les puissances de 2 en deux paquets"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [puissances-de-deux, partition, somme, factorisation]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109835 ; Всероссийская олимпиада по математике, 2005, заключительный этап, 9 класс, задача 05.5.9.6 (авторы Агаханов Н.Х., Богданов И.И.) ; la dernière phrase de la solution imprimée contient une faute de frappe (« 2003 » pour « 1003 »)"
  url: "https://problems.ru/view_problem_details_new.php?id=109835"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109835.html"
---

## Statement

De combien de façons peut-on répartir les nombres $2^0, 2^1, 2^2, \ldots, 2^{2005}$ en deux ensembles
non vides $A$ et $B$ de sorte que l'équation
$$x^2 - S(A)\,x + S(B) = 0$$
ait une racine entière ? ($S(M)$ désigne la somme des nombres de l'ensemble $M$ ; les ensembles $A$ et
$B$ jouent des rôles différents.)

## Hints

1. Si une racine est entière, l'autre l'est aussi : pourquoi ? Quelles sont leur somme et leur produit ?
2. Calcule $(x_1 + 1)(x_2 + 1)$. Que vaut $S(A) + S(B)$ ?
3. Un produit de deux entiers égal à une puissance de $2$ : que peut-on dire de chacun ?
4. Réciproquement, pour chaque choix possible, y a-t-il une seule répartition ? Pense à l'écriture
   d'un entier en base $2$.

## Solution

**Les racines.** Si $x_1$ est une racine entière, la somme des racines vaut $S(A)$, qui est un entier ;
l'autre racine $x_2 = S(A) - x_1$ est donc aussi entière. Le produit $x_1 x_2 = S(B)$ et la somme
$x_1 + x_2 = S(A)$ sont strictement positifs, donc $x_1$ et $x_2$ sont des entiers strictement
positifs. Supposons $x_1 \le x_2$.

**Une factorisation.** Comme $A$ et $B$ partagent tous les nombres $2^0, \ldots, 2^{2005}$,
$$S(A) + S(B) = 2^0 + 2^1 + \cdots + 2^{2005} = 2^{2006} - 1.$$
Alors
$$(x_1 + 1)(x_2 + 1) = x_1 x_2 + x_1 + x_2 + 1 = S(B) + S(A) + 1 = 2^{2006}.$$
Un produit de deux entiers égal à $2^{2006}$ est un produit de deux puissances de $2$ :
$x_1 + 1 = 2^k$ et $x_2 + 1 = 2^{2006-k}$. Comme $x_1 \ge 1$ et $x_1 \le x_2$, l'entier $k$ vérifie
$1 \le k \le 1003$.

**Réciproquement.** Soit $k$ entre $1$ et $1003$, et posons $x_1 = 2^k - 1$, $x_2 = 2^{2006-k} - 1$. Le
nombre $S(A)$ doit valoir
$$p = x_1 + x_2 = 2^k + 2^{2006-k} - 2.$$
Tout entier s'écrit de façon **unique** comme somme de puissances de $2$ distinctes (écriture en base
$2$) ; comme $p < 2^{2006}$ et que ses puissances sont d'exposant au plus $2005$, il y a exactement un
ensemble $A$ qui convient, et $B$ est l'ensemble des autres nombres. Il reste à vérifier que $S(B)$ est
bien égal à $x_1 x_2$ :
$$S(B) = 2^{2006} - 1 - p = 2^{2006} - 2^k - 2^{2006-k} + 1 = (2^k - 1)(2^{2006-k} - 1) = x_1 x_2.$$
Les deux ensembles sont non vides ($p > 0$ et $S(B) > 0$).

**Compter.** Deux valeurs de $k$ différentes donnent deux sommes $p$ différentes, donc deux répartitions
différentes ; et chaque répartition qui convient correspond à un seul $k$. Il y a donc autant de
répartitions que de valeurs de $k$.

**Conclusion.** Il y a $1003$ répartitions.
