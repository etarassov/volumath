---
id: "41231"
title: "Les polynômes de Gauss"
grade: 12
theme: combinatorics
difficulty: 4
duration_min: 45
tags: [partition, polynome, recurrence, coefficients-binomiaux, demonstration]
adapted_from: null
see_also: ["41230", "41232", "41250"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61526 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 11, § 4, задачи 11.99 и 11.100 (последняя добавлена как пункт 3)"
  url: "https://problems.ru/view_problem_details_new.php?id=61526"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61526.html"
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

On pose

$$f_{k,l}(x) = P_{k,l}(0) + P_{k,l}(1)\, x + P_{k,l}(2)\, x^2 + \cdots + P_{k,l}(kl)\, x^{kl} .$$

On admet les égalités, valables pour $k, l \geq 1$ et tout entier $n$ (voir l'exercice 41230) :

$$P_{k,l}(n) - P_{k,l-1}(n) = P_{k-1,l}(n - l), \qquad P_{k,l}(n) - P_{k-1,l}(n) = P_{k,l-1}(n - k) .$$

1. Montrer que $f_{k,l}(x) = f_{k-1,l}(x) + x^k f_{k,l-1}(x) = f_{k,l-1}(x) + x^l f_{k-1,l}(x)$.
2. Pour $0 < x < 1$, on définit le **polynôme de Gauss**
$$g_{k,l}(x) = \frac{(1 - x^{k+l})(1 - x^{k+l-1}) \cdots (1 - x^{l+1})}{(1 - x^k)(1 - x^{k-1}) \cdots (1 - x)}$$
(le numérateur et le dénominateur ont chacun $k$ facteurs), avec $g_{0,l}(x) = 1$. Montrer que
$g_{k,l}(x) = f_{k,l}(x)$. En particulier $g_{k,l}$ est un polynôme.
3. Montrer que $x^{kl} f_{k,l}\left(\frac{1}{x}\right) = f_{k,l}(x)$ pour tout $x \neq 0$.

## Hints

1. Multiplie chaque égalité admise par $x^n$ et additionne sur tous les $n$.
2. Raisonne par récurrence sur $k + l$. Il suffit de vérifier que $g_{k,l}$ vérifie la même relation que $f_{k,l}$, et que $f$ et $g$ coïncident quand $k = 0$ ou $l = 0$.
3. Pour vérifier la relation sur $g$, mets $g_{k,l-1}$ et $x^l g_{k-1,l}$ au même dénominateur. Le facteur commun fait apparaître $(1 - x^l) + x^l(1 - x^k)$.
4. Pour la question 3, que dit l'égalité $P_{k,l}(n) = P_{k,l}(kl - n)$ sur les coefficients de $f_{k,l}$ ?

## Solution

**1.** Multiplions la première égalité admise par $x^n$ et sommons sur $n$ de $0$ à $kl$. À gauche
on obtient $f_{k,l}(x) - f_{k,l-1}(x)$ (les termes de $f_{k,l-1}$ de degré au-delà de $k(l-1)$ sont
nuls). À droite,

$$\sum_n P_{k-1,l}(n - l)\, x^n = x^l \sum_m P_{k-1,l}(m)\, x^m = x^l f_{k-1,l}(x),$$

en posant $m = n - l$. D'où $f_{k,l} = f_{k,l-1} + x^l f_{k-1,l}$. La seconde égalité admise donne de
même $f_{k,l} = f_{k-1,l} + x^k f_{k,l-1}$.

**2.** Notons $[m] = (1 - x)(1 - x^2) \cdots (1 - x^m)$, avec $[0] = 1$. Alors

$$g_{k,l}(x) = \frac{[k + l]}{[k] \, [l]} ,$$

formule qui reste vraie pour $k = 0$ ou $l = 0$, où elle donne $1$.

*Les cas de départ.* Si $k = 0$ ou $l = 0$, la seule écriture possible est l'écriture vide de $0$,
donc $f_{k,l}(x) = 1 = g_{k,l}(x)$.

*La relation.* Pour $k, l \geq 1$,

$$g_{k,l-1} + x^l g_{k-1,l} = \frac{[k+l-1]}{[k]\,[l-1]} + x^l \frac{[k+l-1]}{[k-1]\,[l]} = \frac{[k+l-1]}{[k]\,[l]} \left( (1 - x^l) + x^l (1 - x^k) \right),$$

car $[l] = [l-1](1 - x^l)$ et $[k] = [k-1](1 - x^k)$. La parenthèse vaut $1 - x^{k+l}$, et
$[k+l-1](1 - x^{k+l}) = [k+l]$. Donc

$$g_{k,l} = g_{k,l-1} + x^l g_{k-1,l} .$$

*La récurrence.* Supposons $f_{a,b} = g_{a,b}$ pour tous $a, b \geq 0$ avec $a + b < k + l$. Alors
$f_{k,l} = f_{k,l-1} + x^l f_{k-1,l} = g_{k,l-1} + x^l g_{k-1,l} = g_{k,l}$. Par récurrence sur $k + l$,
$f_{k,l}(x) = g_{k,l}(x)$ pour tous $k, l$ et tout $x$ entre $0$ et $1$.

Le quotient $g_{k,l}(x)$ coïncide donc, sur tout l'intervalle $]0, 1[$, avec le polynôme $f_{k,l}$ à
coefficients entiers positifs.

**3.** D'après l'exercice 41230, $P_{k,l}(n) = P_{k,l}(kl - n)$. Alors

$$x^{kl} f_{k,l}\left(\frac{1}{x}\right) = \sum_{n=0}^{kl} P_{k,l}(n)\, x^{kl - n} = \sum_{m=0}^{kl} P_{k,l}(kl - m)\, x^{m} = \sum_{m=0}^{kl} P_{k,l}(m)\, x^m = f_{k,l}(x),$$

en posant $m = kl - n$. Les coefficients de $f_{k,l}$ se lisent donc de la même façon de gauche à
droite et de droite à gauche.

## Going further

Que vaut $g_{k,l}(1)$, c'est-à-dire $f_{k,l}(1)$ ? Comparer avec l'exercice 41232.
