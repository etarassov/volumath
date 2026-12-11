---
id: "41240"
title: "La file d'attente de la cantine"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, permutations, factorielle, complementaire]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60376 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2 «Комбинаторика», § 3 «Размещения, перестановки и сочетания»"
  url: "https://problems.ru/view_problem_details_new.php?id=60376"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60376.html"
---

## Statement

1. De combien de façons $28$ élèves peuvent-ils se ranger en file devant la cantine ?
2. Même question si Pierre et Paul **ne doivent pas se trouver l'un juste derrière l'autre** (dans un sens comme dans l'autre).

## Hints

1. Pour la première question, combien de choix pour la première place, puis pour la deuxième, etc. ?
2. Compte les files où Pierre et Paul sont voisins, puis retire-les du total.
3. Si Pierre et Paul sont voisins, imagine-les collés en un seul « bloc ». Combien d'objets à ranger ? Et de combien de façons ordonner le bloc lui-même ?

## Solution

**1.** Pour la première place, $28$ choix ; pour la deuxième, $27$ ; et ainsi de suite jusqu'à $1$.
Le nombre de files est
$$28 \times 27 \times 26 \times \cdots \times 1 = 28! .$$

**2.** Comptons les files où Pierre et Paul sont voisins. Collons-les en un bloc : on a alors
$27$ objets à ranger (les $26$ autres élèves et le bloc), ce qui se fait de $27!$ façons. À
l'intérieur du bloc, on peut mettre Pierre devant Paul ou Paul devant Pierre : $2$ façons. Il y
a donc $2 \times 27!$ files où ils sont voisins.

Les files voulues sont toutes les autres :
$$28! - 2 \times 27! = 27! \times (28 - 2) = 26 \times 27! .$$

**Réponses : $28!$ files au total, et $26 \times 27!$ files où Pierre et Paul ne sont pas voisins.**

*Autre méthode pour la question 2.* Rangeons les $27$ élèves autres que Paul : $27!$ façons. Puis
insérons Paul : il y a $28$ places possibles (avant le premier, entre deux élèves, après le dernier),
mais deux sont interdites, juste avant et juste après Pierre. Reste $26$ places : $26 \times 27!$.
