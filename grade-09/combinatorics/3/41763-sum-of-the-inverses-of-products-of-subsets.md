---
id: "41763"
title: "Somme des inverses des produits des parties"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [sous-ensembles, produit, developpement, somme]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97910 ; Турнир городов, VIII турнир (1986/1987), осенний тур, 7-8 класс, задача 4 (автор А. Анджанс)"
  url: "https://problems.ru/view_problem_details_new.php?id=97910"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/97910.html"
---

## Statement

On considère tous les sous-ensembles non vides de $\{1, 2, 3, \ldots, n\}$. Pour chaque sous-ensemble, on prend l'inverse du produit de ses éléments. Calculer la somme de tous ces inverses.

(Par exemple, pour $n = 3$ il y a sept sous-ensembles ; le sous-ensemble $\{1, 3\}$ donne $\frac{1}{3}$ et $\{2\}$ donne $\frac{1}{2}$.)

## Hints

1. Calculez la somme pour $n = 1, 2, 3$ et devinez la réponse.
2. Pour $n = 2$, développez $\left(1 + \frac{1}{1}\right)\left(1 + \frac{1}{2}\right)$ : que reconnaissez-vous ?
3. Dans le développement de $\left(1 + \frac{1}{1}\right)\left(1 + \frac{1}{2}\right)\cdots\left(1 + \frac{1}{n}\right)$, à quoi correspond chaque terme ?

## Solution

Pour $n = 1$, il y a un seul sous-ensemble $\{1\}$ et la somme vaut $1$. Pour $n = 2$ : $\frac{1}{1} + \frac{1}{2} + \frac{1}{1 \times 2} = 2$. Pour $n = 3$, on trouve $1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{2} + \frac{1}{3} + \frac{1}{6} + \frac{1}{6} = 3$. On devine que la somme vaut $n$.

Pour le démontrer, développons le produit
$$P = \left(1 + \frac{1}{1}\right)\left(1 + \frac{1}{2}\right)\left(1 + \frac{1}{3}\right)\cdots\left(1 + \frac{1}{n}\right).$$
Pour développer, on choisit dans chaque parenthèse soit le $1$, soit la fraction $\frac{1}{k}$, et on multiplie les choix. À chaque choix correspond le sous-ensemble des $k$ pour lesquels on a pris $\frac{1}{k}$, et le terme obtenu est exactement l'inverse du produit des éléments de ce sous-ensemble. Le choix où l'on ne prend que des $1$ correspond au sous-ensemble vide et donne le terme $1$. Ainsi
$$P = 1 + (\text{la somme cherchée}).$$

D'autre part, chaque parenthèse se simplifie : $1 + \frac{1}{k} = \frac{k+1}{k}$, et le produit « télescope » :
$$P = \frac{2}{1} \cdot \frac{3}{2} \cdot \frac{4}{3} \cdots \frac{n+1}{n} = n + 1.$$

La somme cherchée vaut donc $P - 1 = n$.

**Réponse : la somme vaut $n$.**
