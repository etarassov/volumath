---
id: "41263"
title: "Découper un escalier en rectangles d'aires toutes différentes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [pavage, denombrement, recurrence, puissances-de-deux, decoupage]
adapted_from: null
see_also: ["41224", "41259"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 115364 ; Всероссийская олимпиада по математике, 2009-2010, окружной этап (10-й класс), задача 06.4.10.8 (автор: Храмцов Д.)"
  url: "https://problems.ru/view_problem_details_new.php?id=115364"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/115364.html"
---

## Statement

Un **escalier de hauteur $n$** est la figure formée des cases d'un carré $n \times n$ situées sur ou
sous une diagonale : ses rangées, de haut en bas, comptent $1, 2, \ldots, n$ cases, alignées à gauche.
La figure montre un escalier de hauteur $4$.

![Un escalier de hauteur 4, formé de rangées de 1, 2, 3 et 4 cases](41263-figure-1.svg)

De combien de façons peut-on découper l'escalier de hauteur $n$ en rectangles dont les côtés suivent
les lignes de la grille, et dont les **aires sont deux à deux différentes** ?

## Hints

1. Marque dans chaque colonne la case du haut. Peut-on trouver deux de ces cases dans un même rectangle ?
2. Combien de rectangles faut-il au minimum ? Que dire de la somme des aires de $n$ rectangles d'aires toutes différentes ?
3. Les aires sont donc exactement $1, 2, \ldots, n$. Considère le rectangle qui contient la case du coin en bas à gauche.
4. Ce rectangle contient une des cases marquées. Calcule son aire en fonction de la hauteur et de la largeur.

## Solution

Numérotons les rangées de $1$ à $n$ de haut en bas, et les colonnes de $1$ à $n$ de gauche à droite :
la rangée $i$ contient les colonnes $1, \ldots, i$. Dans chaque colonne $j$, la case du haut est la
case $(j, j)$ sur la diagonale. Ce sont les **cases marquées** : il y en a $n$.

**Il faut au moins $n$ rectangles.** Deux cases marquées $(j,j)$ et $(k,k)$, avec $j < k$, ne peuvent pas
être dans un même rectangle : celui-ci contiendrait aussi la case $(j, k)$, qui est au-dessus de
la diagonale, donc hors de l'escalier. Donc les $n$ cases marquées sont dans $n$ rectangles
différents.

**Il y a exactement $n$ rectangles, d'aires $1, 2, \ldots, n$.** Les aires sont des entiers
strictement positifs deux à deux différents, donc la somme des aires de $m \geq n$ rectangles est
au moins $1 + 2 + \cdots + n = \frac{n(n+1)}{2}$. Or l'aire de l'escalier est justement
$1 + 2 + \cdots + n$. Il y a donc exactement $n$ rectangles, d'aires $1, 2, \ldots, n$ dans un certain
ordre, et chacun contient **une seule** case marquée.

**Le rectangle du coin.** Soit $R$ le rectangle qui contient la case $(n, 1)$, tout en bas à gauche.
Il contient une case marquée $(k, k)$. Il contient donc le rectangle formé des rangées $k$ à $n$ et des
colonnes $1$ à $k$, de hauteur $a = n - k + 1$ et de largeur $k$, avec $a + k = n + 1$. Son aire est au
moins $a(n + 1 - a)$. Or
$$a(n + 1 - a) - n = (a - 1)(n - a) \geq 0 ,$$
car $1 \leq a \leq n$. Comme toutes les aires sont au plus $n$, on a $a(n+1-a) = n$ et $R$ est
exactement ce rectangle, avec $(a-1)(n-a) = 0$ : $a = 1$ ou $a = n$.

- Si $a = 1$ : $R$ est la dernière rangée, de $n$ cases (aire $n$).
- Si $a = n$ : $R$ est la première colonne, de $n$ cases (aire $n$).

Quand $n \geq 2$, ce sont deux rectangles différents ; quand $n = 1$ il n'y a qu'une façon.
Dans les deux cas, en enlevant $R$, il reste un escalier de hauteur $n - 1$ à découper en rectangles
d'aires $1, 2, \ldots, n - 1$ : c'est le même problème.

**Comptage.** Notons $u_n$ le nombre de découpages. On a $u_1 = 1$, et pour $n \geq 2$, $u_n = 2 u_{n-1}$
(deux choix pour $R$, puis un découpage de l'escalier restant). Donc $u_n = 2^{n-1}$.

**Il y a $2^{n-1}$ découpages.**
