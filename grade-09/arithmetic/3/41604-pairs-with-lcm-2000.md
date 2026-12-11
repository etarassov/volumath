---
id: "41604"
title: "Les paires dont le PPCM vaut 2000"
grade: 9
theme: arithmetic
difficulty: 3
duration_min: 25
tags: [ppcm, nombre-de-diviseurs, decomposition-en-facteurs-premiers, denombrement, principe-multiplicatif]
adapted_from: null
see_also: ["41615"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35071 ; source citée : site web, sans autre précision"
  url: "https://problems.ru/view_problem_details_new.php?id=35071"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35071.html"
---

## Statement

Combien y a-t-il de paires d'entiers naturels non nuls $\{a, b\}$ dont le plus petit commun
multiple est $\mathrm{PPCM}(a, b) = 2000$ ?

L'ordre ne compte pas : $\{16, 125\}$ et $\{125, 16\}$ sont la même paire. Les deux nombres
peuvent être égaux.

## Hints

1. Décompose $2000$ en facteurs premiers. Quels nombres premiers peuvent apparaître dans $a$
   et dans $b$ ?
2. Écris $a = 2^x \times 5^y$ et $b = 2^u \times 5^v$. Que doivent valoir le plus grand des
   deux exposants de $2$, et le plus grand des deux exposants de $5$ ?
3. Compte d'abord les couples ordonnés $(a, b)$, puis déduis-en le nombre de paires.

## Solution

On a $2000 = 2^4 \times 5^3$. Comme $a$ et $b$ divisent $2000$, ils s'écrivent

$$a = 2^x \times 5^y, \qquad b = 2^u \times 5^v ,$$

avec des exposants entiers $x, u$ entre $0$ et $4$ et $y, v$ entre $0$ et $3$. Le PPCM
s'obtient en prenant, pour chaque nombre premier, le plus grand des deux exposants. Il vaut
$2000$ exactement quand le plus grand de $x$ et $u$ est $4$, **et** le plus grand de $y$ et $v$
est $3$.

**Couples ordonnés.** Les couples $(x, u)$ dont le plus grand vaut $4$ : il y a $5$ couples
avec $x = 4$, $5$ couples avec $u = 4$, et le couple $(4, 4)$ a été compté deux fois, soit
$5 + 5 - 1 = 9$ couples. De même, les couples $(y, v)$ dont le plus grand vaut $3$ sont au
nombre de $4 + 4 - 1 = 7$. Ces deux choix sont indépendants, donc il y a $9 \times 7 = 63$
couples ordonnés $(a, b)$.

**Paires.** Parmi ces $63$ couples, un seul a $a = b$ : le couple $(2000, 2000)$. Les $62$
autres se regroupent deux par deux, $(a, b)$ avec $(b, a)$, et chaque groupe donne une seule
paire. Le nombre de paires est donc

$$\frac{62}{2} + 1 = 31 + 1 = 32 .$$

**Il y a $32$ paires.**

## Going further

On peut aussi séparer les cas. Si l'un des nombres vaut $2000$, l'autre est n'importe quel
diviseur de $2000$ : $5 \times 4 = 20$ paires. Sinon, l'un contient $2^4$ sans $5^3$, l'autre
$5^3$ sans $2^4$ : $a = 2^4 \times 5^y$ avec $y \leq 2$ et $b = 2^u \times 5^3$ avec
$u \leq 3$, soit $3 \times 4 = 12$ paires. On retrouve $20 + 12 = 32$.
