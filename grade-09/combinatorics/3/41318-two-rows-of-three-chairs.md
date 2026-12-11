---
id: "41318"
title: "Deux rangées de trois chaises, les petits devant"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, permutations, factorielle, regroupement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 66350 ; Московская математическая регата, 2017/18, 11 класс, задача 11.1.3"
  url: "https://problems.ru/view_problem_details_new.php?id=66350"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/66350.html"
---

## Statement

Dans une salle, six chaises sont disposées en deux rangées de trois, l'une exactement derrière
l'autre. Six personnes, toutes de tailles différentes, arrivent dans la salle.

De combien de façons peut-on les asseoir de sorte que chaque personne du premier rang soit plus
petite que la personne assise juste derrière elle ?

## Hints

1. Sans la condition, combien y a-t-il de façons d'asseoir les six personnes ?
2. Prends une façon quelconque. Que se passe-t-il si tu échanges les deux personnes d'une même
   colonne (l'une devant, l'autre derrière) ?
3. Avec les trois colonnes, on peut faire $8$ combinaisons d'échanges. Combien d'entre elles
   donnent une disposition qui respecte la condition ?

## Solution

Sans condition, il y a $6! = 720$ façons d'asseoir les six personnes.

Appelons **colonne** une paire de chaises l'une derrière l'autre ; il y en a trois. Regroupons les
$720$ dispositions en paquets : deux dispositions sont dans le même paquet si l'on passe de l'une
à l'autre en échangeant, dans certaines colonnes, la personne de devant et celle de derrière.
Chaque colonne peut être échangée ou non, donc chaque paquet contient $2 \times 2 \times 2 = 8$
dispositions : elles ont les mêmes paires de personnes dans les mêmes colonnes, et seul change
qui est devant.

Dans chaque paquet, **exactement une** disposition respecte la condition : dans chaque colonne,
il faut mettre devant le plus petit des deux, et c'est un choix imposé, colonne par colonne.

Le nombre de dispositions qui conviennent est donc le nombre de paquets :

$$\frac{720}{8} = 90.$$

**Il y a $90$ façons de les asseoir.**

## Going further

Autre méthode : on choisit les deux personnes de la première colonne ($15$ façons), puis les deux
de la deuxième parmi les quatre restantes ($6$ façons) ; la troisième colonne reçoit les deux
dernières. Dans chaque colonne, qui est devant est imposé. On retrouve $15 \times 6 = 90$.
