---
id: "41323"
title: "La cible à vingt secteurs"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [cercle, maximum, construction, voisins]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109483 ; Московская математическая олимпиада, 2007, 11 класс, задача 1 (автор Сергеев И.Н.)"
  url: "https://problems.ru/view_problem_details_new.php?id=109483"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109483.html"
---

## Statement

Une cible ronde est partagée en $20$ secteurs, qu'on numérote de $1$ à $20$ dans un certain
ordre en faisant le tour. Par exemple, avec l'ordre

$$1, 20, 5, 12, 9, 14, 11, 8, 16, 7, 19, 3, 17, 2, 15, 10, 6, 13, 4, 18,$$

la plus petite des différences entre les numéros de deux secteurs voisins (en faisant tout le
tour) vaut $12 - 9 = 3$.

a) Avec un autre ordre, cette plus petite différence peut-elle être plus grande que $3$ ?

b) Quelle est sa plus grande valeur possible ?

## Hints

1. Regarde le secteur numéro $10$. Quels numéros peuvent être ses voisins si toutes les
   différences entre voisins dépassent $9$ ?
2. Le secteur $10$ a deux voisins.
3. Pour la construction, essaie d'alterner les « petits » numéros $1$ à $10$ et les « grands »
   $11$ à $20$.

## Solution

**Construction.** Numérotons les secteurs dans l'ordre

$$1, 11, 2, 12, 3, 13, 4, 14, 5, 15, 6, 16, 7, 17, 8, 18, 9, 19, 10, 20.$$

Les différences entre voisins valent $10$ (entre $k$ et $k + 10$) ou $9$ (entre $k + 10$ et
$k + 1$, et aussi entre $20$ et $1$ pour boucler le tour, qui donne $19$). La plus petite vaut
donc $9$. En particulier, la réponse à a) est oui.

**On ne peut pas faire mieux.** Supposons que toutes les différences entre voisins soient au
moins $10$. Le secteur $10$ a deux voisins, dont les numéros $v$ vérifient $v - 10 \ge 10$ ou
$10 - v \ge 10$, c'est-à-dire $v \ge 20$ ou $v \le 0$. Le seul numéro possible est $20$, et il ne
peut pas être deux voisins à la fois. Contradiction.

**Réponses : a) oui ; b) la plus grande valeur possible est $9$.**
