---
id: "41220"
title: "Trois mains de dix cartes et deux cartes au talon"
grade: 12
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, combinaisons, cartes, factorielle]
adapted_from: null
see_also: ["41202", "41218", "41213"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60401 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 3, задача 2.67 (игра в преферанс)"
  url: "https://problems.ru/view_problem_details_new.php?id=60401"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60401.html"
---

## Statement

Dans un jeu de cartes, on utilise $32$ cartes toutes différentes. On distribue $10$ cartes à
chacun des trois joueurs et l'on pose les $2$ cartes restantes à part, au « talon ».

On ne tient pas compte de quel joueur reçoit quelle main : seule compte la façon dont les
$32$ cartes sont séparées en trois mains de $10$ et un talon de $2$. Combien y a-t-il de
distributions différentes ?

## Hints

1. Commence par le cas où les trois mains sont attribuées à des joueurs précis (Nord, Est, Ouest). Choisis la main de Nord, puis celle d'Est, puis celle d'Ouest.
2. Le talon, lui, est toujours reconnaissable. Mais les trois mains peuvent être permutées entre les joueurs : combien de fois chaque distribution est-elle comptée ?

## Solution

**Avec des joueurs nommés.** Choisissons les $10$ cartes du premier joueur parmi $32$, puis
celles du deuxième parmi les $22$ restantes, puis celles du troisième parmi les $12$ restantes ;
les $2$ dernières forment le talon :

$$\binom{32}{10} \binom{22}{10} \binom{12}{10} = \frac{32!}{10! \times 22!} \times \frac{22!}{10! \times 12!} \times \frac{12!}{10! \times 2!} = \frac{32!}{(10!)^3 \times 2!} .$$

**Sans les noms.** Le talon se distingue des mains (il n'a que $2$ cartes), mais les trois mains
sont interchangeables : une distribution sans noms correspond à $3! = 6$ distributions avec
noms, car les trois mains sont toujours différentes. Le nombre cherché est donc

$$\frac{32!}{(10!)^3 \times 2! \times 3!} = 458\,882\,401\,417\,440 .$$

**Il y a $\frac{32!}{(10!)^3 \times 2! \times 3!} \approx \text{4,6} \times 10^{14}$ distributions.**
