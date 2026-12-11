---
id: "41501"
title: "Quatorze brouilles dans un groupe de dix"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [denombrement, combinaisons, double-comptage, majoration, graphe]
adapted_from: null
see_also: ["42223", "41836"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60418 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 3, задача 02.084"
  url: "https://problems.ru/view_problem_details_new.php?id=60418"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60418.html"
---

## Statement

Dans un groupe de $10$ personnes, il y a eu $14$ brouilles : chacune oppose deux personnes, et deux personnes données ne se brouillent qu'une fois au plus.

Montrer que l'on peut malgré tout trouver trois personnes qui sont amies deux à deux, c'est-à-dire parmi lesquelles il n'y a eu aucune brouille.

## Hints

1. Combien y a-t-il de groupes de trois personnes au total ?
2. Une brouille entre Alice et Bruno « abîme » certains groupes de trois. Lesquels, et combien ?
3. Majorer le nombre de groupes abîmés par l'ensemble des brouilles, puis le comparer au nombre total de groupes.

## Solution

**Tous les groupes de trois.** Pour former une liste ordonnée de trois personnes parmi $10$, on a $10$ choix pour la première, $9$ pour la deuxième, $8$ pour la troisième, soit $10 \times 9 \times 8 = 720$ listes. Un même groupe apparaît dans $3 \times 2 \times 1 = 6$ listes, donc il y a $720 : 6 = 120$ groupes de trois personnes.

**Les groupes abîmés.** Un groupe de trois est abîmé s'il contient deux personnes brouillées. Une brouille entre Alice et Bruno abîme les groupes qui contiennent à la fois Alice et Bruno : il suffit de choisir la troisième personne parmi les $8$ autres. Une brouille abîme donc exactement $8$ groupes.

**Comptage.** Avec $14$ brouilles, on abîme au plus $14 \times 8 = 112$ groupes (au plus, car un groupe abîmé par deux brouilles à la fois est compté deux fois).

Comme $112 < 120$, il reste au moins $120 - 112 = 8$ groupes de trois personnes sans aucune brouille.

**Conclusion.** On peut toujours trouver trois personnes amies deux à deux, et même au moins huit groupes de ce type.

## Going further

Le raisonnement marche tant que le nombre de brouilles $b$ vérifie $8b < 120$, c'est-à-dire $b \leqslant 14$. Avec $25$ brouilles, il peut au contraire n'y avoir aucun groupe d'amis : séparer les $10$ personnes en deux équipes de $5$ et brouiller chaque personne avec les $5$ de l'autre équipe. Pourquoi aucun groupe de trois ne convient-il alors ?
