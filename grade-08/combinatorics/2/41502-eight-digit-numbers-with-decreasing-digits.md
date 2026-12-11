---
id: "41502"
title: "Huit chiffres rangés dans l'ordre décroissant"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, chiffres, combinaisons, sous-ensembles, complementaire]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65953 ; Московская математическая регата, 2016/17, 8 класс, задача 8.3.3 (le site renvoie à la tâche 60402)"
  url: "https://problems.ru/view_problem_details_new.php?id=65953"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65953.html"
---

## Statement

Combien existe-t-il de nombres de huit chiffres dont les chiffres sont rangés dans l'ordre strictement décroissant, de la gauche vers la droite ?

Par exemple, $98765420$ convient, mais pas $98776420$ (deux chiffres égaux côte à côte).

## Hints

1. Si on connaît l'ensemble des huit chiffres utilisés, de combien de façons peut-on les écrire dans l'ordre décroissant ?
2. Combien de chiffres différents y a-t-il en tout ? Combien en laisse-t-on de côté ?
3. Choisir les huit chiffres qu'on utilise revient à choisir les deux qu'on n'utilise pas.

## Solution

**Un nombre, c'est un ensemble.** Les chiffres d'un tel nombre sont tous différents, et une fois qu'on sait lesquels sont utilisés, il n'y a qu'une seule façon de les écrire dans l'ordre décroissant. Un tel nombre correspond donc exactement à un choix de $8$ chiffres parmi les $10$ chiffres $0, 1, \ldots, 9$.

Tous ces choix donnent bien un nombre à huit chiffres : le premier chiffre écrit est le plus grand des huit, il est au moins égal à $7$, donc différent de $0$.

**Compter les choix.** Choisir les $8$ chiffres utilisés revient à choisir les $2$ chiffres laissés de côté. Il y a $10$ choix pour le premier, $9$ pour le second, et chaque paire est comptée deux fois : $10 \times 9 : 2 = 45$.

**Conclusion.** Il y a $45$ nombres de huit chiffres dont les chiffres sont strictement décroissants.

## Going further

Même idée, autre question : combien y a-t-il de nombres de $k$ chiffres dont les chiffres sont strictement décroissants ? Et si on autorise des chiffres égaux (ordre simplement décroissant) ?
