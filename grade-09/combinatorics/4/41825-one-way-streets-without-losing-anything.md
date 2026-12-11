---
id: "41825"
title: "Des sens uniques sans rien perdre"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, graphe-oriente, degre, chemin-eulerien, connexite, construction]
adapted_from: null
see_also: ["41822"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30823 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 13, «Графы-2», задача 45"
  url: "https://problems.ru/view_problem_details_new.php?id=30823"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30823.html"
---

## Statement

Dans une ville, on peut aller de n'importe quel carrefour à n'importe quel autre en suivant des rues, et à **chaque carrefour** aboutit un nombre **pair** de rues.

On veut mettre toutes les rues à sens unique de façon que :

a) en respectant les sens, on puisse aller de n'importe quel carrefour à n'importe quel autre ;

b) à chaque carrefour, il y ait autant de rues qui y entrent que de rues qui en sortent.

Montrer que c'est possible.

## Hints

1. Pense à un circuit qui passe exactement une fois par chaque rue.
2. Oriente chaque rue dans le sens où le circuit la parcourt.

## Solution

> **Théorème d'Euler (admis ici, démontré dans l'exercice « Parcourir chaque route une fois »).** Dans un réseau **connexe** (on peut aller de n'importe quel carrefour à n'importe quel autre) où, à chaque carrefour, aboutit un nombre **pair** de routes, il existe un circuit fermé qui emprunte **chaque route exactement une fois**.

Choisissons un tel circuit fermé et mettons chaque rue à sens unique **dans le sens où le circuit la parcourt**.

**a)** Le circuit passe par tous les carrefours et revient à son point de départ. Pour aller du carrefour $X$ au carrefour $Y$, on suit le circuit à partir de $X$ jusqu'à rencontrer $Y$ : cela respecte les sens.

**b)** Chaque fois que le circuit passe par un carrefour, il y entre par une rue et en sort par une autre. Au carrefour de départ, la première sortie est compensée par l'entrée finale. À chaque carrefour, le nombre de rues entrantes est donc égal au nombre de rues sortantes.

**Conclusion :** cette orientation répond aux deux conditions.
