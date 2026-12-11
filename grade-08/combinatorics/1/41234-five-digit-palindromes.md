---
id: "41234"
title: "Les palindromes de cinq chiffres"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, principe-multiplicatif, palindrome, chiffres]
adapted_from: null
see_also: ["0706", "41242"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60346 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2 «Комбинаторика», § 1 «Сложить или умножить?»"
  url: "https://problems.ru/view_problem_details_new.php?id=60346"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60346.html"
---

## Statement

Un nombre est un **palindrome** quand il se lit de la même façon de gauche à droite et de droite
à gauche. Par exemple $54345$ et $17071$ sont des palindromes à cinq chiffres.

Combien existe-t-il de palindromes à cinq chiffres ?

## Hints

1. Écris le nombre $\overline{abcde}$. Que peux-tu dire de $e$ si tu connais $a$ ? De $d$ si tu connais $b$ ?
2. Combien de chiffres faut-il choisir librement pour décrire un palindrome complètement ?
3. Attention au premier chiffre : il n'a pas le droit de valoir $0$.

## Solution

Écrivons le nombre $\overline{abcde}$. Il se lit pareil à l'envers, c'est-à-dire que $\overline{edcba}$
est le même nombre, si et seulement si
$$e = a, \qquad d = b .$$
Le chiffre du milieu $c$ n'est soumis à aucune condition.

Un palindrome est donc entièrement déterminé par ses trois premiers chiffres $a$, $b$, $c$ : les
deux derniers s'en déduisent.

- $a$ est le premier chiffre d'un nombre à cinq chiffres, il ne peut pas valoir $0$ : $9$ choix ;
- $b$ : $10$ choix ;
- $c$ : $10$ choix.

Les choix sont indépendants, donc, par le principe multiplicatif, le nombre de palindromes est
$$9 \times 10 \times 10 = 900 .$$

**Il y a $900$ palindromes à cinq chiffres.**

## Going further

Combien y a-t-il de palindromes à six chiffres ? À sept chiffres ? Dans chaque cas, de combien de
chiffres un palindrome est-il vraiment « libre » ?
