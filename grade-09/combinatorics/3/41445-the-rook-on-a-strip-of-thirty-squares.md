---
id: "41445"
title: "La tour sur une bande de trente cases"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [denombrement, sous-ensembles, combinaisons, reformulation, bijection, puissances-de-deux]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30746 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 60"
  url: "https://problems.ru/view_problem_details_new.php?id=30746"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30746.html"
---

## Statement

Une tour d'échecs est posée sur la case de gauche d'une bande de $30$ cases ($1 \times 30$). À chaque coup, elle avance vers la droite d'autant de cases qu'elle veut (au moins une).

a) De combien de façons peut-elle arriver sur la case de droite ?

b) De combien de façons peut-elle y arriver en exactement $7$ coups ?

## Hints

1. Un trajet est entièrement déterminé par les cases où la tour s'arrête.
2. Numérote les cases de $1$ à $30$. La tour part de $1$ et arrive en $30$ : pour chacune des cases $2, \ldots, 29$, elle s'y arrête ou non.
3. b) Si elle fait $7$ coups, combien de cases intermédiaires visite-t-elle ?

## Solution

Numérotons les cases de $1$ à $30$. Un trajet est connu dès que l'on connaît l'ensemble des cases où la tour s'arrête : le départ $1$ et l'arrivée $30$ sont imposés, et chacune des $28$ cases intermédiaires $2, 3, \ldots, 29$ est ou n'est pas visitée. Réciproquement, n'importe quelle partie de ces $28$ cases donne un trajet (on joue les cases visitées dans l'ordre croissant).

a) Un trajet correspond à une partie de l'ensemble des $28$ cases intermédiaires. Il y a $2$ choix (visitée ou non) pour chacune des $28$ cases, donc
$$2^{28} = 268\,435\,456 \text{ trajets.}$$

b) Un trajet en $7$ coups s'arrête sur $6$ cases intermédiaires exactement. Il y en a autant que de façons de choisir $6$ cases parmi $28$ :
$$\binom{28}{6} = 376\,740.$$

**Réponses : a) $2^{28}$ ; b) $\binom{28}{6} = 376\,740$.**
