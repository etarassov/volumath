---
id: "41533"
title: "La somme 1·n + 2(n−1) + 3(n−2) + … + n·1"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, reformulation, combinaisons, somme, double-comptage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73575, question a) seulement ; журнал «Квант», 1970, № 8, задача М40 (автор Березин В.Н.). La question b) du site n'est pas reprise"
  url: "https://problems.ru/view_problem_details_new.php?id=73575"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/73575.html"
---

## Statement

Calculer la somme
$$S_n = 1 \times n + 2 \times (n-1) + 3 \times (n-2) + \cdots + (n-1) \times 2 + n \times 1.$$

Par exemple $S_3 = 1 \times 3 + 2 \times 2 + 3 \times 1 = 10$.

*Indication : on peut démontrer la formule en comptant les façons de choisir trois nombres parmi $1, 2, \ldots, n+2$.*

## Hints

1. Calculer $S_1$, $S_2$, $S_3$, $S_4$. Reconnaître des nombres connus : $1, 4, 10, 20, \ldots$
2. Compter les triplets $a < b < c$ d'entiers de $\{1, 2, \ldots, n+2\}$, en les classant selon la valeur de l'élément du milieu $b$.
3. Pour $b$ fixé, combien de choix pour $a$ ? Pour $c$ ?

## Solution

**Un problème de comptage.** Comptons les façons de choisir trois nombres $a < b < c$ parmi $\{1, 2, \ldots, n + 2\}$. D'une part, le nombre de choix de trois nombres parmi $n + 2$ est
$$\binom{n+2}{3} = \frac{(n+2)(n+1)n}{6}.$$

**Classement selon l'élément du milieu.** D'autre part, fixons $b$. Alors $a$ peut valoir n'importe lequel des $b - 1$ nombres de $1$ à $b - 1$ ; et $c$ peut valoir n'importe lequel des $n + 2 - b$ nombres de $b + 1$ à $n + 2$. Il y a donc $(b - 1)(n + 2 - b)$ triplets de milieu $b$. Le milieu $b$ peut prendre les valeurs de $2$ à $n + 1$ ; posons $k = b - 1$, qui va de $1$ à $n$ : le nombre de triplets de milieu $b$ est $k(n + 1 - k)$.

Le nombre total de triplets est donc
$$\sum_{k=1}^{n} k(n + 1 - k) = 1 \times n + 2 \times (n-1) + \cdots + n \times 1 = S_n.$$

**Conclusion.**
$$S_n = \binom{n+2}{3} = \frac{n(n+1)(n+2)}{6}.$$
Vérification : $S_3 = \frac{3 \times 4 \times 5}{6} = 10$.
