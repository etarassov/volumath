---
id: "41250"
title: "Le polynôme de Gauss se lit dans les deux sens"
grade: 12
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [polynome, coefficients-binomiaux, symetrie, demonstration]
adapted_from: null
see_also: ["41231", "41230"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61527 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 11 «Последовательности и ряды», § 4 «Многочлены Гаусса» (la source ne donne pas de solution ; la définition est celle de l'exercice 41231)"
  url: "https://problems.ru/view_problem_details_new.php?id=61527"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61527.html"
---

## Statement

Pour des entiers $k \geq 1$ et $l \geq 0$, et pour $x$ réel différent de $0$, $1$ et $-1$ (pour que les dénominateurs ne s'annulent pas), on pose
$$g_{k,l}(x) = \frac{(1 - x^{k+l})(1 - x^{k+l-1}) \cdots (1 - x^{l+1})}{(1 - x^k)(1 - x^{k-1}) \cdots (1 - x)} ,$$
où le numérateur et le dénominateur ont chacun $k$ facteurs. On admet que c'est un polynôme de
degré $kl$ (exercice 41231).

Montrer que $g_{k,l}$ est **palindromique** : $x^{kl}\, g_{k,l}\!\left(\dfrac{1}{x}\right) = g_{k,l}(x)$ pour
tout $x$ réel différent de $0$, $1$ et $-1$. Autrement dit, ses coefficients se lisent de la
même façon dans les deux sens.

## Hints

1. Remplace $x$ par $\frac{1}{x}$ dans chaque facteur $1 - x^m$ et factorise par $x^{-m}$.
2. Combien de facteurs au numérateur ? Combien au dénominateur ? Quel est le produit des puissances de $x$ qui apparaissent ?
3. Les exposants du numérateur sont $l+1, \ldots, l+k$ et ceux du dénominateur $1, \ldots, k$ : leur différence totale est $kl$.

## Solution

Pour tout entier $m \geq 1$,
$$1 - \frac{1}{x^m} = \frac{x^m - 1}{x^m} = -\,x^{-m}\,(1 - x^m).$$

Appliquons-le à chacun des $k$ facteurs du numérateur et des $k$ facteurs du dénominateur de
$g_{k,l}\left(\frac1x\right)$. Les signes $-1$ se compensent (il y en a $k$ au numérateur et $k$ au
dénominateur), et il reste
$$g_{k,l}\!\left(\frac{1}{x}\right) = \frac{x^{-(l+1)} x^{-(l+2)} \cdots x^{-(l+k)}}{x^{-1} x^{-2} \cdots x^{-k}} \times g_{k,l}(x).$$

La puissance de $x$ qui apparaît est
$$x^{-\left[(l+1) + \cdots + (l+k)\right] + (1 + \cdots + k)} = x^{-kl},$$
car $\left[(l+1) + \cdots + (l+k)\right] - (1 + \cdots + k) = kl$ (chacun des $k$ termes du premier
crochet dépasse de $l$ le terme correspondant du second).

Donc $g_{k,l}\left(\frac1x\right) = x^{-kl} g_{k,l}(x)$, c'est-à-dire
$$x^{kl}\, g_{k,l}\!\left(\frac{1}{x}\right) = g_{k,l}(x).$$

**Le polynôme de Gauss $g_{k,l}$ est palindromique.**

## Going further

L'exercice 41231 (question 3) obtient le même résultat par une symétrie des écritures de $n$ en
sommes de termes. Pourquoi les coefficients de $g_{k,l}$ comptent-ils des écritures de $n$ qui
« tiennent dans un rectangle $k \times l$ », et pourquoi une symétrie évidente du rectangle donne-t-elle
le résultat ?
