---
id: "41521"
title: "Deux inconnus ont toujours exactement deux connaissances communes"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, double-comptage, denombrement, bijection, demonstration]
adapted_from: null
see_also: ["41535", "42206"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78236 ; Московская математическая олимпиада, 23-я (1960), 10 класс, 2-й тур, задача 3 ; журнал «Квант», 1971, № 4, задача М76"
  url: "https://problems.ru/view_problem_details_new.php?id=78236"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78236.html"
---

## Statement

Dans une assemblée de $n$ personnes, certaines se connaissent. On sait que deux personnes qui ne se connaissent pas ont exactement deux connaissances communes, et que deux personnes qui se connaissent n'ont aucune connaissance commune.

Montrer que chaque personne connaît le même nombre de personnes.

## Hints

1. Fixer une personne $X$ qui connaît $m$ personnes $a_1, \ldots, a_m$. Que dire de deux de ces personnes $a_i$ et $a_j$ : se connaissent-elles ?
2. Pour deux telles personnes $a_i$, $a_j$, combien ont-elles de connaissances communes ? $X$ en est une : qui est l'autre ? Connaît-elle $X$ ?
3. Compter les personnes que $X$ ne connaît pas, de deux façons. Obtenir une équation en $m$ qui ne dépend que de $n$.

## Solution

Fixons une personne $X$, et notons $a_1, a_2, \ldots, a_m$ ses $m$ connaissances.

**Les connaissances de $X$ ne se connaissent pas entre elles.** Si $a_i$ connaissait $a_j$, alors $X$ et $a_i$, qui se connaissent, auraient une connaissance commune $a_j$ : c'est interdit.

**Chaque paire de connaissances de $X$ a une deuxième connaissance commune.** Deux personnes $a_i$ et $a_j$ ne se connaissent pas, donc elles ont exactement deux connaissances communes. $X$ en est une ; notons $Y_{ij}$ l'autre. La personne $Y_{ij}$ ne connaît pas $X$ : sinon $X$ et $a_i$ (qui se connaissent) auraient la connaissance commune $Y_{ij}$.

**Deux paires différentes ont des $Y$ différents.** Si $Y$ était la deuxième connaissance commune de deux paires différentes, il connaîtrait au moins trois des $a_k$. Ces personnes seraient trois connaissances communes de $X$ et $Y$, qui ne se connaissent pas, alors qu'ils n'en ont que deux.

**Toute personne que $X$ ne connaît pas est un $Y_{ij}$.** Une personne $Z \neq X$ que $X$ ne connaît pas a exactement deux connaissances communes avec $X$, qui sont forcément parmi les $a_k$. Elle est donc le $Y$ de la paire formée de ces deux personnes.

**Comptage.** Il y a $\frac{m(m-1)}{2}$ paires parmi les $a_k$, donc $\frac{m(m-1)}{2}$ personnes que $X$ ne connaît pas (sans compter $X$). Au total :
$$n = 1 + m + \frac{m(m-1)}{2}, \quad\text{soit}\quad m^2 + m + 2 - 2n = 0.$$

Cette équation du second degré en $m$ a un produit de racines égal à $2 - 2n$, négatif dès que $n \geqslant 2$ : elle n'a qu'**une seule racine positive**. Le nombre de connaissances $m$ est donc le même pour toutes les personnes : il est déterminé par $n$.
