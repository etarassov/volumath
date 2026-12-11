---
id: "42229"
title: "Le plus long trajet du touriste dans la vieille ville"
grade: 8
theme: coloring
difficulty: 3
duration_min: 25
tags: [coloriage, coloriage-alterne, parite, graphe, chemin-le-plus-long]
adapted_from: null
see_also: ["0815"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 111897 ; олимпиада Название Математический праздник год Год 2009 Класс Класс 6 задача Номер 5"
  url: "https://problems.ru/view_problem_details_new.php?id=111897"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/111897.html"
---
## Statement

Un touriste curieux veut se promener dans les rues de la vieille ville, depuis la gare (point $A$ du plan) jusqu'à son hôtel (point $B$). Il veut que son trajet soit le plus long possible, mais il ne veut jamais passer deux fois par le même carrefour (et il ne le fait pas). Une rue est un segment du plan entre deux carrefours voisins.

![Le plan de la vieille ville : la gare A et l'hôtel B](42229-figure-1.svg)

Dessiner sur le plan le trajet le plus long possible, et démontrer qu'il n'en existe pas de plus long.

## Hints

1. Compte les carrefours du plan : combien y en a-t-il ? Chaque rue franchie fait arriver sur un carrefour nouveau.
2. Colorie les carrefours en noir et blanc, comme les cases d'un échiquier. Que se passe-t-il pour la couleur du carrefour à chaque rue franchie ?
3. De quelle couleur sont la gare et l'hôtel ? Que dit cela sur la parité du nombre de rues du trajet ?

## Solution

Le plan est un quadrillage de $6 \times 6 = 36$ carrefours.

**Une première borne.** Le touriste commence à la gare $A$, et chaque rue qu'il prend le mène à un carrefour où il n'est pas encore allé. Avec $36$ carrefours au total, il peut donc prendre au plus $35$ rues.

**Colorions en damier.** Colorions les carrefours en noir et blanc comme un échiquier, de sorte que deux carrefours voisins n'aient jamais la même couleur. Chaque rue qu'il prend le fait passer d'un carrefour d'une couleur à un carrefour de l'autre couleur. La gare $A$ et l'hôtel $B$ sont de la même couleur (ils sont à une « diagonale » l'un de l'autre). Pour arriver en $B$ en partant de $A$, il faut donc un nombre **pair** de rues.

**Conclusion pour la borne.** Comme $35$ est impair, le trajet compte au plus $34$ rues.

**Un trajet de $34$ rues.** Le trajet dessiné ci-dessous convient : il passe par $35$ carrefours différents, en laissant de côté un seul carrefour.

![Un trajet de 34 rues de A à B](42229-figure-2.svg)

Ce trajet est le plus long possible : $34$ rues.
