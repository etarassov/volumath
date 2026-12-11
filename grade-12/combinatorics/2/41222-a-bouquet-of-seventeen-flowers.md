---
id: "41222"
title: "Un bouquet de dix-sept fleurs"
grade: 12
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, combinaisons-avec-repetition, reformulation]
adapted_from: null
see_also: ["41207", "7133", "0103"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60407 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 3, задача 2.73"
  url: "https://problems.ru/view_problem_details_new.php?id=60407"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60407.html"
---

## Statement

Un fleuriste vend des œillets, des roses, des glaïeuls, des iris, des tulipes et des bleuets, en
quantité illimitée. Deux fleurs de la même sorte sont identiques.

Combien de bouquets différents de $17$ fleurs peut-on composer ?

## Hints

1. Un bouquet est décrit par six nombres : combien d'œillets, combien de roses, etc. Quelle est leur somme ?
2. Range les fleurs du bouquet par sorte et sépare les sortes par des barres. Combien de barres ?

## Solution

Un bouquet est décrit par les nombres $x_1, \ldots, x_6$ de fleurs de chaque sorte : des
entiers positifs ou nuls de somme $17$. C'est ranger $17$ boules identiques dans $6$ boîtes.

Alignons les fleurs du bouquet, sorte par sorte, en séparant les sortes par $5$ barres. On obtient
une rangée de $17 + 5 = 22$ objets, déterminée par la place des $5$ barres. Inversement, toute
rangée de $17$ fleurs et $5$ barres décrit un bouquet. Le nombre de bouquets est

$$\binom{22}{5} = \frac{22 \times 21 \times 20 \times 19 \times 18}{120} = 26\,334 .$$

**On peut composer $26\,334$ bouquets.**
