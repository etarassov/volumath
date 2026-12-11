---
id: "41236"
title: "Écrire n comme une somme de trois entiers"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, somme-des-premiers-entiers, composition, reformulation]
adapted_from: null
see_also: ["41221", "41205", "41247", "41259"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 76433 ; Московская математическая олимпиада, 1935 (вариант C, 2-й тур, задача 2)"
  url: "https://problems.ru/view_problem_details_new.php?id=76433"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/76433.html"
---

## Statement

Soit $n \geq 3$ un entier. De combien de façons peut-on écrire $n$ comme une somme de **trois**
entiers strictement positifs, quand l'ordre des termes compte ?

(Par exemple $5 = 1 + 1 + 3 = 1 + 3 + 1 = 3 + 1 + 1$ comptent pour trois écritures différentes.)

## Hints

1. Écris $n = x + y + z$ avec $x, y, z \geq 1$. Fixe d'abord $x$. Quelles valeurs peut-il prendre ?
2. Quand $x$ est fixé, combien de valeurs reste-t-il pour $y$ ? Et $z$ est alors imposé.
3. Pour une autre méthode, écris $n$ comme $1 + 1 + \cdots + 1$ et pose deux « barres » entre les $1$.

## Solution

**Première méthode : on fixe $x$.** Le plus petit terme possible est $1$, et il faut laisser au
moins $2$ à $y$ et $z$, donc $x$ prend les valeurs $1, 2, \ldots, n - 2$.

Pour $x$ fixé, il reste $n - x$ à répartir entre $y$ et $z$, tous deux au moins égaux à $1$. On
choisit $y$ parmi $1, 2, \ldots, n - x - 1$, soit $n - x - 1$ valeurs, et $z = n - x - y$ est alors
déterminé.

Le nombre total d'écritures est donc
$$(n - 2) + (n - 3) + \cdots + 2 + 1 = \frac{(n - 2)(n - 1)}{2} .$$

**Seconde méthode : on pose des barres.** Écrivons $n$ comme une file de $n$ jetons. Il y a
$n - 1$ espaces entre deux jetons voisins. Choisir deux de ces espaces pour y placer une barre
découpe la file en trois paquets non vides, dont les tailles sont $x$, $y$, $z$. Réciproquement, une
écriture $n = x + y + z$ donne deux barres. Les écritures sont donc en bijection avec les choix de
deux espaces parmi $n - 1$, soit
$$\binom{n-1}{2} = \frac{(n - 1)(n - 2)}{2} .$$

**Le nombre d'écritures de $n$ comme somme ordonnée de trois entiers strictement positifs est
$\dfrac{(n - 1)(n - 2)}{2}$.**

*Vérification.* Pour $n = 5$ : $\frac{4 \times 3}{2} = 6$ écritures, qui sont $1+1+3$, $1+3+1$,
$3+1+1$, $1+2+2$, $2+1+2$, $2+2+1$.

## Going further

Et si l'on autorise les termes nuls ($x, y, z \geq 0$) ? (Voir l'exercice 41221, où $n = 1000$.)
