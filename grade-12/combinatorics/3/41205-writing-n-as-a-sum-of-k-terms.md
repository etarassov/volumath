---
id: "41205"
title: "Écrire n comme une somme de k termes"
grade: 12
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, combinaisons-avec-repetition, bijection, coefficients-binomiaux, reformulation]
adapted_from: null
see_also: ["41204", "41221", "41236", "1403", "5203", "41208"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30719 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 33"
  url: "https://problems.ru/view_problem_details_new.php?id=30719"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30719.html"
---

## Statement

Soient $n$ et $k$ deux entiers strictement positifs. L'ordre des termes compte : $1 + 2$ et
$2 + 1$ sont deux écritures différentes.

1. De combien de façons peut-on écrire $n$ comme une somme de $k$ entiers **strictement
   positifs** ?
2. De combien de façons peut-on écrire $n$ comme une somme de $k$ entiers **positifs ou nuls** ?

## Hints

1. Écris $n$ comme une somme de $n$ chiffres $1$ : $n = 1 + 1 + \cdots + 1$. Les $k$ termes correspondent à des paquets de $1$ consécutifs.
2. C'est exactement le rangement de $n$ boules identiques dans $k$ boîtes numérotées.
3. Pour la question 2, ajoute $1$ à chaque terme : on se ramène à la question 1 avec un autre total.

## Solution

**1. Termes strictement positifs.** Écrivons $n = 1 + 1 + \cdots + 1$ : il y a $n$ chiffres $1$
et $n - 1$ signes $+$. Une écriture $n = x_1 + x_2 + \cdots + x_k$ avec des $x_i \geq 1$ revient
à regrouper les $1$ en $k$ paquets consécutifs non vides : le premier paquet contient $x_1$
chiffres $1$, le deuxième $x_2$, etc.

Ce regroupement est déterminé par les $k - 1$ signes $+$ que l'on « garde » pour séparer deux
paquets, choisis parmi les $n - 1$ signes. Inversement, tout choix de $k - 1$ signes donne une
écriture. Le nombre d'écritures vaut donc

$$\binom{n-1}{k-1} .$$

(Il vaut $0$ si $k > n$, ce qui est bien normal.)

**2. Termes positifs ou nuls.** Si $n = y_1 + \cdots + y_k$ avec des $y_i \geq 0$, posons
$x_i = y_i + 1$. Alors les $x_i$ sont strictement positifs et

$$x_1 + x_2 + \cdots + x_k = n + k .$$

Inversement, toute écriture de $n + k$ en $k$ termes strictement positifs redonne, en retirant
$1$ à chaque terme, une écriture de $n$ en $k$ termes positifs ou nuls. D'après la question 1,
le nombre cherché vaut

$$\binom{n+k-1}{k-1} .$$

**Réponses : $\binom{n-1}{k-1}$ écritures en termes strictement positifs, $\binom{n+k-1}{k-1}$
en termes positifs ou nuls.**

C'est le même problème que ranger $n$ boules identiques dans $k$ boîtes numérotées (exercice
41204) : le terme $x_i$ est le nombre de boules dans la boîte $i$.
