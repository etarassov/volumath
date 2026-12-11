---
id: "41247"
title: "Neuf noix dans trois poches"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, reformulation, somme-des-premiers-entiers, combinaisons-avec-repetition]
adapted_from: null
see_also: ["41206", "41204", "41236", "41217", "41210"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 104048 ; Кружок «ВМШ 57 школы», 7 класс, 2005/06, занятие 13 «Свобода выбора», задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=104048"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/104048.html"
---

## Statement

De combien de façons peut-on répartir neuf noix dans trois poches ? (Les poches sont différentes :
la poche de gauche, celle du milieu et celle de droite. Les noix sont identiques, et une poche peut
rester vide.)

## Hints

1. Une répartition est donnée par trois nombres : le nombre de noix dans chaque poche. Que vaut leur somme ?
2. Fixe le nombre de noix de la première poche. Combien de choix reste-t-il pour la deuxième ?
3. Quand les deux premières poches sont remplies, la troisième est imposée.

## Solution

La première poche peut contenir $0, 1, 2, \ldots, 9$ noix : $10$ possibilités. Examinons chacune.

- Si la première poche reçoit $0$ noix, il reste $9$ noix pour les deux autres poches. La deuxième en reçoit $0, 1, \ldots, 9$ : $10$ façons.
- Si la première reçoit $1$ noix, il en reste $8$, la deuxième en reçoit $0, 1, \ldots, 8$ : $9$ façons.
- Et ainsi de suite : avec $k$ noix dans la première poche, il y a $10 - k$ choix pour la deuxième.
- Si la première reçoit les $9$ noix, la deuxième n'en reçoit aucune : $1$ façon.

Une fois les deux premières poches remplies, la troisième reçoit les noix qui restent : rien
d'autre à choisir. Le nombre total est
$$10 + 9 + 8 + \cdots + 2 + 1 = \frac{10 \times 11}{2} = 55 .$$

**Il y a $55$ façons de répartir les noix.**

## Going further

Avec $n$ noix, on trouve $\frac{(n+1)(n+2)}{2}$ répartitions. C'est le nombre de solutions de
$x + y + z = n$ en entiers positifs ou nuls (exercices 41206 et 41204 : mêmes boules, d'autres
boîtes).
