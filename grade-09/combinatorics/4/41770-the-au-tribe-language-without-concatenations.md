---
id: "41770"
title: "La langue de la tribu Au"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [denombrement, mots, maximum, majoration, puissances-de-deux]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64628 ; Всероссийская олимпиада по математике, 2013-2014, 1-й этап, 3-й вариант, 10 класс, задача 10.3 (автор И. И. Богданов)"
  url: "https://problems.ru/view_problem_details_new.php?id=64628"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/64628.html"
---

## Statement

La tribu Au utilise deux lettres, « a » et « y ». Certaines suites de ces lettres sont des **mots** de la langue, chaque mot ayant au moins $1$ et au plus $13$ lettres. On sait que si on écrit deux mots l'un à la suite de l'autre (le même deux fois est permis), la suite obtenue n'est **jamais** un mot.

Quel est le plus grand nombre possible de mots dans une telle langue ?

## Hints

1. Combien y a-t-il de suites de $13$ lettres au plus ? Et de suites d'exactement $7$ lettres, de $8$ lettres, ... ?
2. Pour réaliser la condition, pourquoi les suites de $7$ à $13$ lettres conviennent-elles toutes comme mots ?
3. Pour montrer qu'on ne peut pas faire mieux, fixez un mot $s$ de $7$ lettres, et regardez les suites $st$ pour les mots $t$ de $6$ lettres ou moins.

## Solution

Il y a $2^n$ suites de $n$ lettres, donc $2 + 2^2 + \cdots + 2^{13} = 2^{14} - 2$ suites de $1$ à $13$ lettres.

**On peut avoir $2^{14} - 2^7$ mots.** Prenons pour mots **toutes** les suites de $7$ à $13$ lettres. Si on écrit deux mots à la suite, on obtient au moins $7 + 7 = 14$ lettres : ce n'est pas un mot. Le nombre de mots est $2^7 + 2^8 + \cdots + 2^{13} = 2^{14} - 2^7$.

**On ne peut pas faire mieux.** Partageons les suites de $1$ à $13$ lettres en deux sortes : les « courtes » (de $1$ à $6$ lettres), au nombre de $2 + 2^2 + \cdots + 2^6 = 2^7 - 2$, et les « longues » (de $7$ à $13$ lettres).

*Cas 1 : il n'y a aucun mot de $7$ lettres.* Alors le nombre de mots est au plus $(2^{14} - 2) - 2^7 < 2^{14} - 2^7$.

*Cas 2 : il y a un mot $s$ de $7$ lettres.* Soit $k$ le nombre de mots courts (de $6$ lettres ou moins). Pour chaque mot court $t$, la suite $st$ a entre $8$ et $13$ lettres, et ce n'est pas un mot (c'est la concaténation de deux mots). Ces $k$ suites $st$ sont deux à deux distinctes (des $t$ différents donnent des suites différentes), et ce sont des suites longues. Elles ne sont pas des mots. Le nombre de mots longs est donc au plus $(2^7 + \cdots + 2^{13}) - k = 2^{14} - 2^7 - k$. Au total, le nombre de mots est au plus $k + (2^{14} - 2^7 - k) = 2^{14} - 2^7$.

Dans les deux cas, on a au plus $2^{14} - 2^7$ mots.

**Réponse : $2^{14} - 2^7 = 16\,256$ mots.**
