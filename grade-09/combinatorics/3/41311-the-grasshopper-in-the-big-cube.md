---
id: "41311"
title: "La sauterelle dans le grand cube"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, chemins, anagrammes, bijection, reformulation]
adapted_from: null
see_also: ["41304", "41321"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30749 ; Генкин С.А., Итенберг И.В., Фомин Д.В. «Ленинградские математические кружки», Киров, 1994, гл. 11, задача 63"
  url: "https://problems.ru/view_problem_details_new.php?id=30749"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30749.html"
---

## Statement

Un grand cube de $10 \times 10 \times 10$ est formé de $1\,000$ petits cubes. Une sauterelle est
assise au centre $O$ d'un des petits cubes situés dans un coin du grand cube.

À chaque saut, elle va au centre d'un petit cube qui a une face commune avec celui où elle se
trouve, **à condition que sa distance au point $O$ augmente**.

De combien de façons la sauterelle peut-elle aller jusqu'au petit cube du coin opposé ?

## Hints

1. Place-toi dans un repère dont l'origine est $O$ et dont les axes suivent les arêtes du grand
   cube. Que fait un saut aux coordonnées de la sauterelle ?
2. Pourquoi la sauterelle ne peut-elle jamais reculer dans une direction ?
3. Le trajet est entièrement décrit par une suite de lettres A, B, C qui disent dans quelle
   direction se fait chaque saut. Combien de lettres ? Combien de chaque ?

## Solution

Prenons $O$ comme origine, avec trois axes le long des arêtes du grand cube, et l'arête d'un
petit cube comme unité. Les centres des petits cubes sont les points de coordonnées entières
$(x, y, z)$ avec $0 \le x, y, z \le 9$, et l'arrivée est le point $(9, 9, 9)$.

Un saut fait passer à un cube voisin : une seule coordonnée change, de $+1$ ou de $-1$. Comme
toutes les coordonnées sont positives ou nulles, la distance à $O$, dont le carré vaut
$x^2 + y^2 + z^2$, augmente si et seulement si la coordonnée qui change **augmente**. La
sauterelle avance donc toujours : chaque saut augmente de $1$ l'une des trois coordonnées.

Pour aller de $(0, 0, 0)$ à $(9, 9, 9)$, il faut $9$ sauts dans chaque direction, soit $27$ sauts.
Notons A un saut dans la direction des $x$, B dans celle des $y$, C dans celle des $z$. Un trajet
est exactement un mot de $27$ lettres qui contient $9$ A, $9$ B et $9$ C, et inversement chaque tel
mot décrit un trajet qui reste dans le cube (aucune coordonnée ne dépasse $9$).

Il reste à compter ces mots, c'est-à-dire les anagrammes de AAAAAAAAABBBBBBBBBCCCCCCCCC. On
choisit les $9$ places des A parmi $27$, puis les $9$ places des B parmi les $18$ restantes, les C
prenant les places qui restent. Ou bien, avec la méthode des lettres colorées : $27!$ mots si
toutes les lettres étaient différentes, et chaque vrai mot est compté $9!$ fois à cause des A,
$9!$ fois à cause des B et $9!$ fois à cause des C. Le nombre de trajets est

$$\frac{27!}{9! \times 9! \times 9!} = 227\,873\,431\,500.$$

**La sauterelle a $27!/(9!)^3$ trajets possibles, environ $228$ milliards.**
