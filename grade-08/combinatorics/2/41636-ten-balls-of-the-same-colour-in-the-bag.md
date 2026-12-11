---
id: "41636"
title: "Combien de boules tirer pour en avoir dix de la même couleur ?"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, principe-des-tiroirs, tiroirs, minimum, pire-cas]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60352 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 2, задача 02.018"
  url: "https://problems.ru/view_problem_details_new.php?id=60352"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60352.html"
---

## Statement

Un sac contient $70$ boules qui ne diffèrent que par la couleur : $20$ rouges, $20$ bleues, $20$ jaunes, et les autres sont noires ou blanches (on ne sait pas combien de chaque).

Combien faut-il tirer de boules, au minimum, sans regarder, pour être sûr d'en avoir au moins $10$ de la même couleur ?

## Hints

1. Placez-vous dans le pire cas : on tire beaucoup de boules sans jamais en avoir $10$ de la même couleur. Combien de boules d'une couleur peut-on avoir sans atteindre $10$ ?
2. Il y a $10$ boules noires ou blanches en tout. Dans le pire cas, comment sont-elles réparties ?
3. Montrez que $37$ boules ne suffisent pas, et que $38$ suffisent.

## Solution

**$37$ boules ne suffisent pas.** Supposons qu'il y ait $5$ boules noires et $5$ boules blanches. On peut tirer $9$ rouges, $9$ bleues, $9$ jaunes, $5$ noires et $5$ blanches : c'est $9 + 9 + 9 + 5 + 5 = 37$ boules, et aucune couleur n'a $10$ boules.

**$38$ boules suffisent.** Supposons qu'on ait tiré $38$ boules sans avoir $10$ boules d'une même couleur. Il y a au plus $9$ boules de chacune des trois couleurs rouge, bleue, jaune, soit au plus $27$ boules. Il reste donc au moins $38 - 27 = 11$ boules noires ou blanches. Mais il n'y a que $10$ boules noires ou blanches dans le sac : contradiction. Donc parmi $38$ boules, il y en a au moins $10$ de la même couleur.

**Il faut tirer $38$ boules.**
