---
id: "41230"
title: "Des escaliers dans un rectangle k × l"
grade: 12
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [partition, diagramme-de-young, bijection, symetrie, demonstration]
adapted_from: null
see_also: ["41231", "41232", "41250"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61525 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 11, § 4 «Многочлены Гаусса», задача 11.98"
  url: "https://problems.ru/view_problem_details_new.php?id=61525"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61525.html"
---

## Statement

Pour des entiers $k, l \geq 0$ et $n$, on note $P_{k,l}(n)$ le nombre d'écritures de $n$ comme
somme d'**au plus $k$ termes**, tous des entiers compris entre $1$ et $l$, sans tenir compte de
l'ordre. Par convention, $P_{k,l}(0) = 1$ (l'écriture vide) et $P_{k,l}(n) = 0$ si $n < 0$.

Par exemple $P_{2,3}(4) = 2$, car $4 = 3 + 1 = 2 + 2$ (l'écriture $4$ a un terme trop grand et
$2 + 1 + 1$ a trop de termes).

On représente une écriture $n = a_1 + a_2 + \cdots + a_m$, avec $a_1 \geq a_2 \geq \cdots \geq a_m$,
par un escalier de cases : une rangée de $a_1$ cases, en dessous une rangée de $a_2$ cases, etc.,
toutes alignées à gauche. Les écritures comptées par $P_{k,l}(n)$ sont celles dont l'escalier tient
dans un rectangle de $k$ rangées et $l$ colonnes.

Démontrer, pour $k, l \geq 1$ :

1. $P_{k,l}(n) - P_{k,l-1}(n) = P_{k-1,l}(n - l)$ ;
2. $P_{k,l}(n) - P_{k-1,l}(n) = P_{k,l-1}(n - k)$ ;
3. $P_{k,l}(n) = P_{l,k}(n)$ ;
4. $P_{k,l}(n) = P_{k,l}(kl - n)$.

## Hints

1. Dans la question 1, la différence compte les écritures qui ont au moins un terme égal à $l$. Que se passe-t-il si l'on retire ce terme ?
2. Dans la question 2, la différence compte les écritures qui ont exactement $k$ termes. Retire $1$ à chaque terme.
3. Pour la question 3, lis l'escalier par colonnes au lieu de lignes.
4. Pour la question 4, regarde les cases du rectangle $k \times l$ qui ne sont **pas** dans l'escalier, en tournant le rectangle d'un demi-tour.

## Solution

**1.** Une écriture comptée par $P_{k,l}(n)$ a tous ses termes au plus égaux à $l$. Celles qui
n'ont aucun terme égal à $l$ sont comptées par $P_{k,l-1}(n)$. La différence
$P_{k,l}(n) - P_{k,l-1}(n)$ compte donc les écritures (au plus $k$ termes, tous $\leq l$) qui ont
au moins un terme égal à $l$.

Retirons l'un des termes égaux à $l$ : il reste une écriture de $n - l$ en au plus $k - 1$ termes,
tous $\leq l$. Inversement, ajouter un terme $l$ à une telle écriture redonne une écriture de $n$ du
type voulu, et les deux opérations se défont l'une l'autre. D'où
$P_{k,l}(n) - P_{k,l-1}(n) = P_{k-1,l}(n - l)$.

**2.** La différence $P_{k,l}(n) - P_{k-1,l}(n)$ compte les écritures qui ont **exactement** $k$
termes, tous entre $1$ et $l$. Retirons $1$ à chacun des $k$ termes (c'est-à-dire la première
colonne de l'escalier) : on obtient une écriture de $n - k$ en au plus $k$ termes (ceux qui valaient
$1$ disparaissent), tous au plus égaux à $l - 1$. Inversement, ajouter $1$ à chacun des termes d'une
telle écriture complétée par des zéros jusqu'à $k$ termes redonne une écriture de $n$ en exactement
$k$ termes. D'où $P_{k,l}(n) - P_{k-1,l}(n) = P_{k,l-1}(n - k)$.

**3.** Lisons l'escalier par colonnes : la $j$-ième colonne contient autant de cases qu'il y a de
termes $\geq j$. Les longueurs des colonnes, de gauche à droite, forment une suite décroissante de
somme $n$ : c'est une autre écriture de $n$, dont l'escalier est le symétrique du premier par
rapport à la diagonale. Si le premier escalier tient dans $k$ rangées et $l$ colonnes, le symétrique
tient dans $l$ rangées et $k$ colonnes. La symétrie se défait en l'appliquant deux fois. Donc
$P_{k,l}(n) = P_{l,k}(n)$.

**4.** Plaçons l'escalier dans le coin en haut à gauche du rectangle de $k$ rangées et $l$
colonnes, en complétant l'écriture par des zéros : $a_1 \geq a_2 \geq \cdots \geq a_k \geq 0$. Les cases
du rectangle hors de l'escalier sont au nombre de $kl - n$ ; dans la rangée $i$ il y en a
$l - a_i$. Tournons le rectangle d'un demi-tour : ces cases forment alors un escalier calé en haut
à gauche, dont les rangées ont pour longueurs

$$l - a_k \geq l - a_{k-1} \geq \cdots \geq l - a_1 \geq 0 .$$

C'est une écriture de $kl - n$ en au plus $k$ termes, tous $\leq l$. En recommençant, on retrouve
l'escalier de départ. Donc $P_{k,l}(n) = P_{k,l}(kl - n)$.
