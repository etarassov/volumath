---
id: "42230"
title: "Le criquet qui saute de 50 cm : huit points à visiter"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, chemin-hamiltonien, distance, minimum, quadrillage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116673 ; олимпиада Название Московская математическая олимпиада год Год 2012 Номер 75 класс Класс 8 задача Номер 2"
  url: "https://problems.ru/view_problem_details_new.php?id=116673"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/116673.html"
---
## Statement

Un criquet ne sait sauter que d'exactement $50$ cm. Il veut passer par les $8$ points marqués sur la figure (le côté d'un carreau mesure $10$ cm).

![Huit points marqués sur un quadrillage de 50 cm de côté](42230-figure-1.svg)

Quel est le plus petit nombre de sauts qu'il devra faire ? Il peut aussi se poser sur d'autres points du plan, y compris des points qui ne sont pas des nœuds du quadrillage. Il peut commencer et finir où il veut.

## Hints

1. Regarde chaque point marqué : combien d'autres points marqués sont à exactement $50$ cm de lui ?
2. Avec $7$ sauts, le criquet visite au plus $8$ points. Que faudrait-il pour qu'il passe par les $8$ points marqués en $7$ sauts ?
3. Cherche un trajet de $8$ sauts. Il a le droit de se poser une fois sur un point non marqué, en dehors du quadrillage.

## Solution

Plaçons un repère où l'unité est $10$ cm et l'origine est le coin en bas à gauche du quadrillage. Les quatre coins sont $(0,0)$, $(5,0)$, $(5,5)$, $(0,5)$, et les quatre autres points marqués sont $(1,2)$, $(2,4)$, $(3,1)$, $(4,3)$. Un saut mesure $5$ unités.

**Qui est à $50$ cm de qui ?** Les côtés du grand carré mesurent exactement $5$ unités : chaque coin est à $50$ cm des deux coins voisins. Chaque point intérieur a un seul « voisin à $50$ cm » parmi les points marqués :

- $(1,2)$ est à $5$ de $(5,5)$ ($\sqrt{4^2 + 3^2} = 5$) ;
- $(2,4)$ est à $5$ de $(5,0)$ ;
- $(3,1)$ est à $5$ de $(0,5)$ ;
- $(4,3)$ est à $5$ de $(0,0)$.

On vérifie qu'aucune autre paire de points marqués n'est à exactement $5$ unités.

**Il faut au moins $8$ sauts.** Pour visiter $8$ points avec seulement $7$ sauts (ou moins), il faudrait partir d'un point marqué et que chaque saut arrive sur un nouveau point marqué, sans jamais se poser ailleurs. Chaque point intérieur n'a qu'un seul voisin à $50$ cm : il ne pourrait qu'être au début ou à la fin du trajet, car un point au milieu du trajet a besoin de deux voisins (le précédent et le suivant). Or il y a quatre points intérieurs et seulement deux extrémités : c'est impossible. (Avec $6$ sauts ou moins, on visite au plus $7$ points.)

**Un trajet de $8$ sauts.** Le trajet suivant passe par les $8$ points marqués, avec un seul point d'appui non marqué $X = (1, 7)$ :
$$(3,1) \to (0,5) \to (5,5) \to (1,2) \to X \to (4,3) \to (0,0) \to (5,0) \to (2,4).$$
Chaque saut mesure bien $5$ unités :

- $(3,1) \to (0,5)$ : $3^2 + 4^2 = 25$ ;
- $(0,5) \to (5,5)$ : $5$ ;
- $(5,5) \to (1,2)$ : $4^2 + 3^2 = 25$ ;
- $(1,2) \to (1,7)$ : $5$ ;
- $(1,7) \to (4,3)$ : $3^2 + 4^2 = 25$ ;
- $(4,3) \to (0,0)$ : $4^2 + 3^2 = 25$ ;
- $(0,0) \to (5,0)$ : $5$ ;
- $(5,0) \to (2,4)$ : $3^2 + 4^2 = 25$.

![Un trajet de 8 sauts, avec un point d'appui hors du quadrillage](42230-figure-2.svg)

**Réponse.** Le plus petit nombre de sauts est $8$.
