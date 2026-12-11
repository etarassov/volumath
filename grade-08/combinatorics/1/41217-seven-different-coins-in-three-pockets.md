---
id: "41217"
title: "Sept pièces différentes dans trois poches"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, principe-multiplicatif, puissances]
adapted_from: null
see_also: ["41208", "41219", "41247", "41223"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60348 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 1 «Сложить или умножить?», задача 2.14"
  url: "https://problems.ru/view_problem_details_new.php?id=60348"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60348.html"
---

## Statement

Hugo a sept pièces de monnaie, toutes différentes. De combien de façons peut-il les répartir dans
ses trois poches ? (Une poche peut rester vide.)

## Hints

1. Ne regarde pas les poches, regarde les pièces : chaque pièce doit aller quelque part. Combien de choix a-t-elle ?

## Solution

Chacune des sept pièces va dans l'une des trois poches, et les choix des différentes pièces sont
indépendants. Par le principe multiplicatif, le nombre de répartitions est

$$3 \times 3 \times 3 \times 3 \times 3 \times 3 \times 3 = 3^7 = 2187 .$$

**Hugo a $2187$ façons de répartir ses pièces.**

## Going further

Que devient la réponse si les sept pièces sont identiques ? (Voir l'exercice 41247.)
