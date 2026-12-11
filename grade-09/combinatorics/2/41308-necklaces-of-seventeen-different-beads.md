---
id: "41308"
title: "Des colliers de dix-sept perles différentes"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, permutations, factorielle, cercle, symetrie]
adapted_from: null
see_also: ["4425", "1002", "41332"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60374 ; Алфутова Н.Б., Устинов А.В. «Алгебра и теория чисел», МЦНМО, 2002, задача 02.040"
  url: "https://problems.ru/view_problem_details_new.php?id=60374"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60374.html"
---

## Statement

On enfile $17$ perles, toutes différentes, sur un fil que l'on referme pour faire un collier.

Deux colliers sont les mêmes si l'on peut passer de l'un à l'autre en faisant glisser les perles
le long du fil (ce qui revient à faire tourner le collier) ou en retournant le collier.

Combien de colliers différents peut-on fabriquer ?

## Hints

1. Commence par ranger les $17$ perles sur $17$ places numérotées autour d'un cercle. Combien de
   façons ?
2. Un même collier correspond à plusieurs de ces rangements : ceux qu'on obtient en le faisant
   tourner. Combien y en a-t-il ?
3. N'oublie pas qu'on peut aussi retourner le collier.

## Solution

Imaginons $17$ places numérotées autour d'un cercle. On peut y ranger les $17$ perles de $17!$
façons.

**Rotations.** Prenons un rangement et faisons-le tourner de $0, 1, 2, \ldots, 16$ crans. On
obtient $17$ rangements, tous différents (la perle rouge, par exemple, change de place à chaque
fois), qui donnent tous le même collier. Les $17!$ rangements se regroupent donc par paquets de
$17$, ce qui laisse $17! / 17 = 16!$ façons de placer les perles « à rotation près ».

On peut aussi le voir directement : on tourne le collier pour que la perle rouge soit en haut,
puis on place les $16$ autres perles sur les $16$ places restantes, dans le sens des aiguilles
d'une montre : $16!$ façons.

**Retournement.** Retourner le collier lit les perles dans l'autre sens. Un collier et son
retourné sont donc deux rangements à rotation près différents (avec $17$ perles différentes,
lire dans un sens ou dans l'autre ne donne jamais la même suite à partir de la perle rouge :
la perle qui suit la rouge n'est pas la même), mais ils représentent le même collier. Les $16!$
rangements se regroupent par paires, et le nombre de colliers est

$$\frac{16!}{2} = 8 \times 15! = 10\,461\,394\,944\,000.$$

**On peut fabriquer $16!/2 = 8 \times 15!$ colliers différents.**
