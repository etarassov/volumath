---
id: "41812"
title: "Trois amis jouent aux dames"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [parite, graphe, double-comptage, systeme]
adapted_from: null
see_also: ["41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32824 ; Кружок ВМШ 57 школы, 7 класс, 2005/06, занятие 12 «Турниры», задача 2 (aussi 2001/02, занятие 9)"
  url: "https://problems.ru/view_problem_details_new.php?id=32824"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/32824.html"
---

## Statement

Trois amis jouent aux dames : chaque partie oppose deux d'entre eux, et deux amis peuvent jouer plusieurs parties l'un contre l'autre. Le premier a joué $25$ parties, le deuxième a joué $17$ parties.

Le troisième a-t-il pu jouer :

a) $34$ parties ?

b) $35$ parties ?

c) $56$ parties ?

## Hints

1. Note $a$ le nombre de parties entre le 1er et le 2e, $b$ entre le 1er et le 3e, $c$ entre le 2e et le 3e.
2. Chaque partie est jouée par deux personnes.
3. c) Le troisième joue chaque partie contre le premier ou contre le deuxième.

## Solution

Avec $a$, $b$, $c$ comme dans l'indice 1, le premier a joué $a + b = 25$ parties, le deuxième $a + c = 17$ et le troisième $b + c$.

**a)** Si $b + c = 34$, la somme $(a+b) + (a+c) + (b+c) = 2(a+b+c)$ vaut $25 + 17 + 34 = 76$, donc $a + b + c = 38$. On en tire $a = 38 - 34 = 4$, $b = 38 - 17 = 21$, $c = 38 - 25 = 13$. Ces nombres conviennent : $4 + 21 = 25$, $4 + 13 = 17$, $21 + 13 = 34$. **Oui**, c'est possible.

**b)** Si $b + c = 35$, alors $2(a+b+c) = 25 + 17 + 35 = 77$, qui est impair : impossible, car chaque partie est comptée deux fois. **Non.**

**c)** Chaque partie du troisième joueur l'oppose au premier ou au deuxième, donc le troisième joue au plus $25 + 17 = 42$ parties. $56 > 42$ : **non.**
