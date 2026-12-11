---
id: "41628"
title: "Dix-sept parallèles et vingt-quatre méridiens sur un globe"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 8
tags: [denombrement, principe-multiplicatif, decoupage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 103824 ; Математический праздник, 1998, 6 класс, задача 1 (автор Семенова М.)"
  url: "https://problems.ru/view_problem_details_new.php?id=103824"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/103824.html"
---

## Statement

Sur un globe terrestre, on a tracé $17$ parallèles (des cercles parallèles à l'équateur) et $24$ méridiens
(des demi-cercles qui vont du pôle Nord au pôle Sud).

En combien de parties la surface du globe est-elle découpée ?

## Hints

1. Faites d'abord le dessin avec seulement les parallèles : en combien de bandes la surface est-elle découpée ?
2. Chaque méridien coupe toutes les bandes. Que fait l'ensemble des méridiens à une seule bande ?
3. Les $24$ méridiens découpent le globe en $24$ « quartiers d'orange » : chaque quartier est coupé par les parallèles.

## Solution

Les $17$ parallèles découpent le globe en $17 + 1 = 18$ bandes (deux calottes polaires et $16$ bandes entre elles).

Les $24$ méridiens sont des demi-cercles qui relient les deux pôles. Ils partagent chaque bande en
$24$ morceaux : en faisant le tour de la bande, on traverse $24$ méridiens et on revient au départ, donc il y a
autant de morceaux que de méridiens.

Il y a donc $18$ bandes de $24$ morceaux chacune : $18 \times 24 = 432$.

**La surface du globe est découpée en $432$ parties.**

(Attention aux calottes polaires : chacune est elle aussi coupée en $24$ morceaux par les méridiens, qui se
rejoignent au pôle.)
