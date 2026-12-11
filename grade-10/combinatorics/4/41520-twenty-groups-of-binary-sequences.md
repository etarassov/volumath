---
id: "41520"
title: "Vingt groupes de suites de zéros et de uns"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [denombrement, combinaisons, partition, principe-des-tiroirs, suites]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67027 ; Московская математическая олимпиада, 85-я (2022), 10 класс, задача 6 (автор Райгородский А.М.)"
  url: "https://problems.ru/view_problem_details_new.php?id=67027"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/67027.html"
---

## Statement

Sur le tableau, on a écrit toutes les suites de longueur $2022$ formées de $1011$ zéros et de $1011$ uns. Deux suites sont dites *compatibles* si elles ont le même terme à exactement $4$ positions.

Montrer que l'on peut répartir toutes ces suites en $20$ groupes de façon que deux suites compatibles ne soient jamais dans le même groupe.

## Hints

1. Deux suites compatibles ont le même terme à $4$ positions. Parmi ces $4$ positions, combien de fois ce terme est-il un $1$ ? Utiliser que les deux suites ont chacune $1011$ uns.
2. Regarder seulement les cinq premières positions. Combien de façons de placer trois uns dans ces cinq positions ?
3. Former un groupe pour chaque choix de trois positions parmi les cinq premières où se trouvent des uns. Toute suite est-elle dans un groupe ?

## Solution

**Les deux suites compatibles.** Soient deux suites compatibles. Elles ont exactement $4$ positions où elles coïncident, donc $2022 - 4 = 2018$ positions où elles diffèrent. Dans ces positions, la première suite a un $1$ et la seconde un $0$, ou l'inverse. Les deux suites ayant le même nombre de uns ($1011$), il y a autant de positions du premier type que du second : $2018 : 2 = 1009$ de chaque. Donc la première suite a $1011 - 1009 = 2$ uns sur les positions de coïncidence, et la seconde aussi. Ainsi, *deux suites compatibles ont exactement deux uns et deux zéros en commun*.

**Les groupes.** Regardons les cinq premiers termes d'une suite. Ils contiennent soit au moins trois uns, soit au moins trois zéros (car $5 = 2 + 3$ : si on a au plus deux uns, on a au moins trois zéros).

- Pour chacun des $\binom{5}{3} = 10$ choix de trois positions parmi les cinq premières, on forme un groupe : celui des suites qui ont un $1$ en chacune de ces trois positions. Deux suites d'un même groupe ont au moins trois uns en commun, donc elles ne sont pas compatibles.
- De même, pour chacun des $10$ choix de trois positions parmi les cinq premières, on forme un groupe de suites qui ont un $0$ à ces trois positions. Deux suites d'un même groupe ont au moins trois zéros en commun, donc elles ne sont pas compatibles.

**Tout le monde est placé.** Toute suite a au moins trois uns ou au moins trois zéros parmi ses cinq premiers termes, donc entre dans l'un de ces $20$ groupes (si plusieurs conviennent, on en choisit un). 

**Conclusion.** On a réparti les suites en $20$ groupes sans aucune paire compatible dans un même groupe.
