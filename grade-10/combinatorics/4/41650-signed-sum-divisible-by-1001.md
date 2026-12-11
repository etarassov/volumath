---
id: "41650"
title: "Dix nombres au tableau et un total divisible par 1001"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [principe-des-tiroirs, tiroirs, sous-ensembles, divisibilite, restes, puissances-de-deux]
adapted_from: null
see_also: ["41651"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35415 (la page ne donne pas d'autre source)"
  url: "https://problems.ru/view_problem_details_new.php?id=35415"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35415.html"
---

## Statement

Dix entiers naturels sont écrits au tableau.

Montrer qu'on peut en choisir quelques-uns (au moins un) et placer entre eux des signes « $+$ » et « $-$ » (le premier nombre choisi étant précédé de $+$ ou de $-$) de façon que la somme algébrique obtenue soit divisible par $1\,001$.

## Hints

1. Combien de sous-ensembles de ces dix nombres peut-on former ? Comparez avec $1\,001$.
2. À chaque sous-ensemble, associez le reste de la division par $1\,001$ de la somme de ses éléments.
3. Que peut-on dire de deux sous-ensembles qui ont le même reste ? Comment en tirer une somme avec des signes ?

## Solution

Un ensemble de dix nombres a $2^{10} = 1\,024$ sous-ensembles (en comptant l'ensemble vide) : chaque nombre est pris ou non.

Associons à chaque sous-ensemble $S$ le reste $r(S)$ de la division de la somme de ses éléments par $1\,001$. Il n'y a que $1\,001$ restes possibles ($0, 1, \ldots, 1\,000$), alors qu'il y a $1\,024 > 1\,001$ sous-ensembles. D'après le principe des tiroirs, il existe deux sous-ensembles **différents** $S$ et $T$ avec le même reste.

Alors $\Sigma(S) - \Sigma(T)$ est divisible par $1\,001$, où $\Sigma$ désigne la somme des éléments. Les éléments communs à $S$ et $T$ se simplifient : si on note $S'$ l'ensemble des éléments de $S$ qui ne sont pas dans $T$ et $T'$ l'ensemble de ceux de $T$ qui ne sont pas dans $S$, alors
$$\Sigma(S) - \Sigma(T) = \Sigma(S') - \Sigma(T').$$
C'est une somme algébrique des éléments de $S' \cup T'$, avec le signe $+$ pour ceux de $S'$ et $-$ pour ceux de $T'$. Comme $S \neq T$, l'un des deux ensembles $S'$ ou $T'$ n'est pas vide : on a bien choisi au moins un nombre.

**On peut toujours obtenir une somme algébrique divisible par $1\,001$.**

(Le nombre $1\,001$ n'a rien de spécial : le même argument marche pour tout entier $m \leq 2^{10} - 1$ à la place de $1\,001$.)
