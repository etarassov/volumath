---
id: "41527"
title: "Dix matchs nuls au tir à la corde"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [construction, paires, combinaisons, denombrement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67301 ; Турнир городов, 45-й турнир (2023/24), весенний тур, сложный вариант, 8-9 класс, задача 1 ; Московская математическая олимпиада 2024, 8 класс, задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=67301"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/67301.html"
---

## Statement

$12$ enfants, tous de forces différentes, viennent au cours d'éducation physique. Le professeur les répartit $10$ fois en deux équipes de $6$, à chaque fois d'une façon nouvelle, et fait disputer un match de tir à la corde.

Est-il possible que les $10$ matchs se soient tous terminés par un match nul, c'est-à-dire que les deux équipes aient eu à chaque fois exactement la même force totale ?

## Hints

1. Il suffit de trouver des forces qui conviennent. Essaie avec les forces $1, 2, \ldots, 12$.
2. Regroupe les enfants par paires dont la somme des forces est toujours la même.
3. Une équipe formée de trois de ces paires a toujours la même force. De combien de façons peut-on choisir ces trois paires ?

## Solution

Montrons que c'est possible avec des forces égales à $1, 2, 3, \ldots, 12$.

**Des paires équilibrées.** On regroupe les enfants en $6$ paires de force totale $13$ :

$$(1, 12), \quad (2, 11), \quad (3, 10), \quad (4, 9), \quad (5, 8), \quad (6, 7).$$

La force totale des $12$ enfants est $6 \times 13 = 78$. Une équipe formée de trois paires a une force de $3 \times 13 = 39$, et l'autre équipe, formée des trois autres paires, aussi : le match est nul.

**Dix répartitions différentes.** On met toujours la paire $(1, 12)$ dans la première équipe, avec deux des cinq autres paires. Choisir deux paires parmi cinq : $5$ choix pour la première, $4$ pour la seconde, et chaque choix est compté deux fois, soit $5 \times 4 : 2 = 10$ façons.

Ces $10$ répartitions sont toutes différentes, car la première équipe (celle de l'enfant de force $1$) n'est jamais la même.

**Réponse.** Oui, c'est possible, par exemple avec des forces $1, 2, \ldots, 12$ et les $10$ répartitions décrites ci-dessus.

## Going further

Pourquoi fixer la paire $(1, 12)$ ? Si on choisissait librement trois paires sur six, on obtiendrait $20$ choix, mais chaque répartition serait comptée deux fois : choisir trois paires pour une équipe, c'est aussi choisir les trois autres pour l'autre équipe. On retrouve bien $20 : 2 = 10$.
