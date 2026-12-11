---
id: "41620"
title: "Un numéro de téléphone palindrome"
grade: 9
theme: probability-statistics
difficulty: 2
duration_min: 15
tags: [probabilite, equiprobabilite, denombrement, palindrome, principe-multiplicatif]
adapted_from: null
see_also: ["0706"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65313 ; Заочная олимпиада по теории вероятностей и статистике, 2011, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=65313"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65313.html"
---

## Statement

Dans la ville d'un savant distrait, les numéros de téléphone ont $7$ chiffres. Le savant retient
facilement un numéro quand c'est un **palindrome**, c'est-à-dire quand il se lit de la même façon
de gauche à droite et de droite à gauche, comme $4\,435\,344$. Le numéro $3\,723\,627$, lui, n'est
pas un palindrome.

Certains chiffres sont interdits en première position (par exemple le $0$), mais on ne sait pas
lesquels.

Un nouvel ami donne son numéro au savant ; on suppose que tous les numéros autorisés ont la même
probabilité. Quelle est la probabilité que le savant le retienne facilement ?

## Hints

1. Appelle $m$ le nombre de chiffres autorisés en première position. Combien y a-t-il de numéros
   en tout ?
2. Un palindrome de $7$ chiffres est entièrement déterminé par ses premiers chiffres. Combien ?
3. Le nombre $m$ doit disparaître à la fin du calcul.

## Solution

Soit $m$ le nombre de chiffres autorisés en première position. Les six autres chiffres sont
quelconques : il y a $m \times 10^6$ numéros.

Un palindrome $\overline{abcdcba}$ est entièrement déterminé par ses quatre premiers chiffres
$a, b, c, d$ : les trois derniers recopient les trois premiers à l'envers. Et toute suite
$a, b, c, d$ avec $a$ autorisé donne un palindrome autorisé, puisque son dernier chiffre $a$
n'est soumis à aucune restriction. Il y a donc $m \times 10^3$ palindromes.

Comme tous les numéros sont équiprobables, la probabilité cherchée est

$$\frac{m \times 10^3}{m \times 10^6} = \frac{1}{1\,000} .$$

**La probabilité vaut $\text{0,001}$**, quels que soient les chiffres interdits au début.

## Going further

Et avec des numéros de $8$ chiffres ? De $n$ chiffres ?
