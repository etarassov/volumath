---
id: "41310"
title: "La somme de tous les nombres qu'on peut écrire"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, somme, chiffres, permutations, double-comptage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30741 ; Алфутова Н.Б., Устинов А.В. «Алгебра и теория чисел», МЦНМО, 2002, задача 2.41 (пункт б)"
  url: "https://problems.ru/view_problem_details_new.php?id=30741"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30741.html"
---

## Statement

a) Trouver la somme de tous les nombres de trois chiffres que l'on peut écrire avec les chiffres
$1$, $2$, $3$, $4$ (un chiffre peut être répété).

b) Trouver la somme de tous les nombres de sept chiffres que l'on obtient en rangeant de toutes
les façons possibles les chiffres $1$, $2$, $3$, $4$, $5$, $6$, $7$ (chacun une fois).

## Hints

1. Combien y a-t-il de nombres dans chaque cas ? Les additionner un par un serait trop long.
2. Fais la somme colonne par colonne : d'abord tous les chiffres des unités, puis ceux des
   dizaines, etc.
3. Dans combien de nombres le chiffre $3$ est-il le chiffre des unités ?

## Solution

**a)** Il y a $4 \times 4 \times 4 = 64$ nombres. Additionnons-les comme en colonnes.

Regardons d'abord les chiffres des unités. Le chiffre des unités vaut $1$ dans $4 \times 4 = 16$
nombres (les deux autres chiffres sont libres), et de même pour $2$, $3$ et $4$. La somme de tous
les chiffres des unités est donc

$$16 \times (1 + 2 + 3 + 4) = 16 \times 10 = 160.$$

Le même raisonnement donne $160$ pour la somme des chiffres des dizaines et $160$ pour celle des
chiffres des centaines. La somme cherchée est

$$160 \times 100 + 160 \times 10 + 160 \times 1 = 160 \times 111 = 17\,760.$$

**b)** Il y a $7! = 5\,040$ nombres. Fixons une position, par exemple les unités. Le chiffre des
unités vaut $1$ dans $6! = 720$ nombres (les six autres chiffres se rangent librement dans les six
autres positions), et de même pour chacun des chiffres $2$ à $7$. La somme des chiffres des unités
vaut donc

$$720 \times (1 + 2 + \cdots + 7) = 720 \times 28 = 20\,160.$$

C'est la même chose pour chacune des sept positions, et donc la somme vaut

$$20\,160 \times 1\,111\,111 = 22\,399\,997\,760.$$

**Réponses : a) $17\,760$ ; b) $28 \times 6! \times 1\,111\,111 = 22\,399\,997\,760$.**

## Going further

En b), on peut aussi regrouper les nombres par paires : à chaque nombre, on associe celui où l'on
a remplacé chaque chiffre $c$ par $8 - c$. Les deux nombres d'une paire ont pour somme
$8\,888\,888$, et il y a $5\,040 / 2 = 2\,520$ paires, d'où $2\,520 \times 8\,888\,888$, qui
redonne le même résultat.
