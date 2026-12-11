---
id: "41213"
title: "Couper le jeu en deux avec deux as de chaque côté"
grade: 12
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, combinaisons, cartes, double-comptage]
adapted_from: null
see_also: ["41201", "41220"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30745 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 59"
  url: "https://problems.ru/view_problem_details_new.php?id=30745"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30745.html"
---

## Statement

Un jeu de $36$ cartes, toutes différentes, contient $4$ as. On partage ce jeu en deux tas de
$18$ cartes. Les deux tas ne sont pas distingués : seule compte la façon dont les cartes sont
séparées.

De combien de façons peut-on faire ce partage pour que chaque tas contienne exactement deux as ?

## Hints

1. Commence par les as : de combien de façons peut-on les séparer en deux paires, sans distinguer les tas ?
2. Une fois les as placés, les deux tas sont distinguables (on sait lequel contient quel as). Il reste à répartir les $32$ autres cartes.

## Solution

**Les as.** Il faut séparer les $4$ as en deux paires. L'as de pique est avec l'un des $3$
autres as, et les deux restants forment l'autre paire : $3$ façons.

**Les autres cartes.** Une fois les as séparés, les deux tas se distinguent : l'un contient
l'as de pique, l'autre non. Chaque tas doit recevoir $16$ des $32$ autres cartes. Il suffit de
choisir les $16$ cartes qui accompagnent l'as de pique :

$$\binom{32}{16} = 601\,080\,390$$

façons.

**Total.**

$$3 \times \binom{32}{16} = 1\,803\,241\,170 .$$

On peut aussi raisonner avec des tas numérotés : $\binom{4}{2}$ choix des as du premier tas,
$\binom{32}{16}$ choix des autres cartes, puis on divise par $2$ car l'ordre des tas ne compte
pas, ce qui redonne $\frac{6 \times \binom{32}{16}}{2} = 3 \binom{32}{16}$.

**Il y a $3\binom{32}{16} = 1\,803\,241\,170$ partages.**
