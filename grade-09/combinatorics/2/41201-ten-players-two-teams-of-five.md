---
id: "41201"
title: "Dix joueurs, deux équipes de cinq"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, combinaisons, equipes, double-comptage]
adapted_from: null
see_also: ["41202", "41218", "41213"]
same_as: ["0527"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30692 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 6"
  url: "https://problems.ru/view_problem_details_new.php?id=30692"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30692.html"
---

## Statement

Dix amis veulent jouer au basket. Ils doivent se répartir en deux équipes de $5$ joueurs.
Les deux équipes n'ont pas de nom ni de couleur : seule compte la façon dont les dix amis sont
séparés.

De combien de façons peuvent-ils former les deux équipes ?

## Hints

1. Commence par compter les façons de choisir **une** équipe de $5$ joueurs parmi les $10$. Le choix de cette équipe détermine-t-il l'autre ?
2. Pour choisir $5$ joueurs parmi $10$, compte d'abord les listes **ordonnées** de $5$ joueurs, puis demande-toi combien de listes donnent la même équipe.
3. Une répartition $\{A, B\}$ apparaît-elle une fois ou deux fois quand on compte « l'équipe choisie » ?

## Solution

**Choisir une équipe de cinq.** Formons d'abord une liste ordonnée de $5$ joueurs : $10$ choix
pour le premier, $9$ pour le deuxième, et ainsi de suite, soit

$$10 \times 9 \times 8 \times 7 \times 6 = 30\,240 \text{ listes.}$$

Une même équipe de $5$ joueurs s'écrit dans $5 \times 4 \times 3 \times 2 \times 1 = 120$ ordres
différents. Il y a donc $30\,240 : 120 = 252$ équipes de $5$ joueurs possibles.

**De l'équipe à la répartition.** Une fois une équipe choisie, les $5$ autres joueurs forment
forcément la seconde équipe. Mais chaque répartition en deux équipes $A$ et $B$ a été comptée
**deux fois** : une fois quand on a choisi $A$, une fois quand on a choisi $B$. Il faut donc
diviser par $2$ :

$$\frac{252}{2} = 126 .$$

**Autre méthode.** Regardons un joueur précis, par exemple Léo. Une répartition est entièrement
décrite par les $4$ coéquipiers de Léo, choisis parmi les $9$ autres joueurs. Il y a
$\frac{9 \times 8 \times 7 \times 6}{4 \times 3 \times 2 \times 1} = 126$ façons de les choisir,
et cette fois rien n'est compté deux fois.

**Il y a $126$ façons de former les deux équipes.**
