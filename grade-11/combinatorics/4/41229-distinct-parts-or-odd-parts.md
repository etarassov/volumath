---
id: "41229"
title: "Termes distincts ou termes impairs"
grade: 11
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [partition, bijection, puissances-de-deux, base-deux, demonstration]
adapted_from: null
see_also: ["41228", "41264"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61513 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 11, § 3, задача 11.86"
  url: "https://problems.ru/view_problem_details_new.php?id=61513"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61513.html"
---

## Statement

On écrit un entier $n \geq 1$ comme une somme d'entiers strictement positifs, sans tenir compte de
l'ordre.

1. Écrire toutes les façons d'écrire $6$ comme somme d'entiers **tous différents**, puis toutes les
   façons de l'écrire comme somme d'entiers **tous impairs**. Que remarque-t-on ?
2. Montrer que, pour tout $n$, il y a autant d'écritures de $n$ en termes tous différents que
   d'écritures en termes tous impairs. On cherchera une correspondance explicite entre les deux.

## Hints

1. Un terme pair peut se couper en deux moitiés égales. Que donne $6$ ? Et $4$ ?
2. Tout entier s'écrit $2^k \times m$ avec $m$ impair. Que se passe-t-il si l'on coupe $2^k m$ en $2^k$ termes égaux à $m$ ?
3. Pour revenir en arrière, il faut regrouper les termes égaux à $m$. Si l'on a $7$ termes égaux à $m$, comment les regrouper en paquets de tailles $1, 2, 4, 8, \ldots$ toutes différentes ? Pense à l'écriture de $7$ en base $2$.

## Solution

**1.** En termes tous différents : $6$, $5 + 1$, $4 + 2$, $3 + 2 + 1$, soit $4$ écritures. En
termes tous impairs : $5 + 1$, $3 + 3$, $3 + 1 + 1 + 1$, $1 + 1 + 1 + 1 + 1 + 1$, soit aussi $4$
écritures.

**2.** Tout entier $a \geq 1$ s'écrit de façon unique $a = 2^k \times m$ avec $k \geq 0$ et $m$
impair : on divise $a$ par $2$ tant que c'est possible.

*Des termes différents vers des termes impairs.* Partons d'une écriture de $n$ en termes tous
différents. Remplaçons chaque terme $2^k m$ ($m$ impair) par $2^k$ termes égaux à $m$. La somme ne
change pas, et tous les termes sont maintenant impairs. Appelons $F$ cette transformation. Par
exemple $6 = 4 + 2$ devient $1 + 1 + 1 + 1 + 1 + 1$, et $6 = 6$ devient $3 + 3$.

*Des termes impairs vers des termes différents.* Partons d'une écriture de $n$ en termes impairs.
Pour chaque valeur impaire $m$, notons $c$ le nombre de termes égaux à $m$. Écrivons $c$ en base
$2$, c'est-à-dire comme somme de puissances de $2$ toutes différentes :
$c = 2^{k_1} + 2^{k_2} + \cdots$ ; cette écriture est unique. Regroupons alors les $c$ termes égaux
à $m$ en paquets de $2^{k_1}$, $2^{k_2}$, … termes, et remplaçons chaque paquet par sa somme
$2^{k_1} m$, $2^{k_2} m$, … Appelons $G$ cette transformation. Par exemple $3 + 1 + 1 + 1$ :
trois termes égaux à $1$, et $3 = 2 + 1$, d'où $3 + 2 + 1$.

*Les termes obtenus par $G$ sont tous différents.* Deux termes $2^{k} m$ et $2^{k'} m'$ issus de
valeurs impaires $m \neq m'$ sont différents, car l'écriture « puissance de $2$ fois impair » est
unique. Deux termes issus de la même valeur $m$ s'écrivent $2^{k_1} m$ et $2^{k_2} m$ avec
$k_1 \neq k_2$, donc sont différents.

*$F$ et $G$ se défont l'une l'autre.* Si l'on applique $G$ puis $F$, chaque paquet redevient ses
$2^{k_i}$ termes égaux à $m$ : on retrouve l'écriture de départ. Si l'on applique $F$ puis $G$ à une
écriture en termes différents, les termes de la forme $2^k m$ pour un même $m$ impair ont des $k$
tous différents ; $F$ produit $c = \sum 2^k$ termes égaux à $m$, et $G$ les regroupe selon l'écriture
de $c$ en base $2$, c'est-à-dire précisément en paquets de $2^k$ termes : on retrouve les termes
$2^k m$ de départ.

Ainsi $F$ établit une correspondance un à un entre les deux familles d'écritures.

**Il y a autant d'écritures de $n$ en termes tous différents que d'écritures en termes tous
impairs.**
