---
id: "42007"
title: "Cinquante villes et au plus deux escales"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, minimum, connexite, construction]
adapted_from: null
see_also: ["42008", "42032", "42024"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78653 ; Московская математическая олимпиада, 31-я (1968), 7 класс, 1 тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=78653"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/78653.html"
---

## Statement

On veut relier $50$ villes par des lignes aériennes (chaque ligne relie deux villes) de façon que, de n'importe quelle ville, on puisse aller dans n'importe quelle autre en faisant **au plus deux escales** (c'est-à-dire en prenant au plus trois vols). Comment relier les villes avec le plus petit nombre possible de lignes ?

## Hints

1. Pour la construction, pensez à une ville qui sert de plaque tournante.
2. Pour montrer qu'on ne peut pas faire mieux, comptez les lignes nécessaires pour que toutes les villes soient reliées entre elles : ajoutez les villes une à une à celles déjà atteintes à partir d'une ville de départ.

## Solution

**Réponse : $49$ lignes.**

*Avec $49$ lignes, c'est possible.* Choisissons une ville $P$ et relions-la à chacune des $49$ autres. Pour aller d'une ville à une autre, on passe par $P$ : on prend deux vols, avec une seule escale. Il y a $49$ lignes.

*Avec moins de $49$ lignes, c'est impossible.* Il faut en particulier pouvoir aller de n'importe quelle ville à n'importe quelle autre. Montrons qu'il faut au moins $49$ lignes pour cela.

Fixons une ville $A$. Par hypothèse, on peut atteindre toutes les autres depuis $A$. Classons les villes autres que $A$ dans l'ordre où on les atteint : d'abord les villes reliées directement à $A$, puis celles reliées à l'une d'elles, etc. À chaque ville $X \ne A$, associons la ligne par laquelle on l'a atteinte pour la première fois, depuis une ville déjà atteinte. Deux villes différentes ont des lignes différentes : une ligne a deux extrémités, mais elle sert à atteindre la plus tardive des deux seulement. On obtient ainsi $49$ lignes **différentes**, une pour chaque ville autre que $A$.

Il y a donc au moins $49$ lignes. Le minimum est $49$.
