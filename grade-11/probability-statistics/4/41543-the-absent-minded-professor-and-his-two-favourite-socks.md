---
id: "41543"
title: "Le professeur distrait et ses deux chaussettes préférées"
grade: 11
theme: probability-statistics
difficulty: 4
duration_min: 30
tags: [esperance, probabilite, variable-aleatoire, denombrement, combinaisons]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65342 ; Заочная олимпиада по теории вероятностей и статистике, 2012, задача 18"
  url: "https://problems.ru/view_problem_details_new.php?id=65342"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65342.html"
---

## Statement

Sur un étendoir, $n$ chaussettes sont suspendues dans un ordre aléatoire (comme elles sortent de la machine à laver). Deux d'entre elles sont les chaussettes préférées d'un professeur distrait. Un drap qui sèche cache les chaussettes ; le professeur les décroche une par une, à tâtons, sans pouvoir les distinguer.

Quelle est l'espérance du nombre de chaussettes décrochées au moment où il a pour la première fois ses deux chaussettes préférées ?

## Hints

1. Modéliser la situation : les places des deux chaussettes préférées dans l'ordre de décrochage forment une paire $\{a, b\}$ de numéros entre $1$ et $n$. Combien de paires, et sont-elles équiprobables ?
2. Le nombre $X$ de chaussettes décrochées est le plus grand des deux numéros. Pour $k$ fixé, combien de paires ont pour maximum $k$ ?
3. Calculer $E(X) = \sum k \cdot P(X = k)$ avec la somme $\sum_{k=1}^{n} k(k-1) = \frac{(n-1)n(n+1)}{3}$.

## Solution

**Le modèle.** Les rangs auxquels le professeur décroche ses deux chaussettes préférées forment une paire $\{a, b\}$ de nombres distincts parmi $1, \ldots, n$ ; toutes les paires sont équiprobables, et il y en a $\binom{n}{2} = \frac{n(n-1)}{2}$. Le nombre $X$ de chaussettes décrochées est $\max(a, b)$.

**Loi de $X$.** Pour $2 \leqslant k \leqslant n$, la paire a pour maximum $k$ si l'un des deux numéros est $k$ et l'autre est l'un des $k - 1$ nombres plus petits : il y a $k - 1$ paires. Donc
$$P(X = k) = \frac{k - 1}{n(n-1)/2} = \frac{2(k-1)}{n(n-1)}.$$

**Espérance.**
$$E(X) = \sum_{k=2}^{n} k \cdot \frac{2(k-1)}{n(n-1)} = \frac{2}{n(n-1)} \sum_{k=1}^{n} k(k-1).$$
Or $\sum_{k=1}^{n} k(k-1) = \frac{(n-1)n(n+1)}{3}$ (on peut le vérifier par récurrence, ou en remarquant que $3k(k-1) = (k+1)k(k-1) - k(k-1)(k-2)$ : la somme se télescope). Donc
$$E(X) = \frac{2}{n(n-1)} \times \frac{(n-1)n(n+1)}{3} = \frac{2(n+1)}{3}.$$

**Réponse.** En moyenne, le professeur décroche $\frac{2(n+1)}{3}$ chaussettes.
