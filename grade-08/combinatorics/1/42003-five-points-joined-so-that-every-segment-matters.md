---
id: "42003"
title: "Cinq points reliés : chaque segment compte"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [graphe, connexite, arbre, construction]
adapted_from: null
see_also: ["42004", "42014"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78492 ; Московская математическая олимпиада, 26-я (1963), 7 класс, 2 тур, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=78492"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/78492.html"
---

## Statement

On appelle système **relié** un ensemble de points joints par des segments tels que l'on puisse aller de n'importe quel point à n'importe quel autre en suivant ces segments. (Si deux segments se croisent en dehors d'un point, on ne peut pas passer de l'un à l'autre en ce croisement.)

Peut-on relier cinq points en un système relié de façon que, **quel que soit le segment que l'on efface**, il reste exactement deux systèmes reliés, sans aucun lien entre eux ?

## Hints

1. Essayez avec peu de segments : combien en faut-il au minimum pour relier cinq points ?
2. Dessinez les cinq points sur une ligne.

## Solution

**Réponse : oui.**

Appelons les points $A$, $B$, $C$, $D$, $E$ et joignons-les « en chaîne » :
$$A - B - C - D - E .$$
Ce système est relié. Si on efface un segment, par exemple $CD$, il reste d'un côté $A - B - C$, de l'autre $D - E$ : deux morceaux reliés, sans lien entre eux. C'est vrai quel que soit le segment effacé : la chaîne se coupe en deux là où l'on efface.

## Going further

Une chaîne n'est pas la seule solution : un point central joint aux quatre autres convient aussi (effacer un segment isole le point au bout). Au contraire, avec un triangle, on peut effacer un côté sans rien casser : un segment « compte » seulement s'il ne fait pas partie d'un circuit fermé.
