---
id: "42032"
title: "Le cube 3 × 3 × 3 : combien de petits cubes enlever ?"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [graphe, connexite, maximum, double-comptage, construction, cube]
adapted_from: null
see_also: ["42007"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64656 ; Турнир городов, 35-й (2013/14), весенний тур, сложный вариант, 8-9 класс, задача 6 (Марачёв А.)"
  url: "https://problems.ru/view_problem_details_new.php?id=64656"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/64656.html"
---

## Statement

Un grand cube de $3 \times 3 \times 3$ est collé à partir de $27$ petits cubes de côté $1$. On enlève des petits cubes de façon que la figure restante ait les deux propriétés suivantes :

- vue perpendiculairement à chacune des six faces du grand cube, la figure apparaît comme un carré plein $3 \times 3$ (on ne voit aucun trou : on voit $9$ cubes) ;
- en passant d'un petit cube à un autre par une face commune, on peut aller de chaque petit cube de la figure à chacun des autres.

Quel est le plus grand nombre de petits cubes que l'on peut enlever ?

## Hints

1. Comptez le nombre de faces de petits cubes que l'on voit depuis l'extérieur (six directions).
2. Si l'on garde $n$ petits cubes, combien de faces sont cachées parce que deux cubes sont collés ? Combien de collages faut-il au moins pour que la figure soit d'un seul tenant ?
3. Comparez le nombre total de faces $6n$ au nombre de faces visibles plus le nombre de faces cachées.

## Solution

**Réponse : $14$ cubes.**

On garde $n$ petits cubes ; on veut montrer que $n \ge 13$, puis que $n = 13$ est possible.

**Borne : $n \ge 13$.** Les $n$ petits cubes ont en tout $6n$ faces. Depuis chacune des six directions, on voit $9$ faces de cubes différents : cela donne $6 \times 9 = 54$ faces visibles, toutes différentes (une face n'est visible que depuis une seule direction).

D'autre part, la figure est d'un seul tenant : il faut au moins $n - 1$ collages entre deux cubes pour relier $n$ cubes (en partant d'un cube et en ajoutant les autres dans l'ordre où on les atteint, chacun est atteint par un nouveau collage). Chaque collage cache deux faces (une de chaque cube), qui ne sont donc pas visibles. Il y a au moins $2(n-1)$ faces cachées.

Les faces visibles et les faces cachées sont des faces différentes, donc
$$6n \ge 54 + 2(n - 1), \qquad\text{soit}\qquad 4n \ge 52, \qquad n \ge 13 .$$
On enlève donc au plus $27 - 13 = 14$ cubes.

**Exemple avec $13$ cubes.** La figure ci-dessous montre les trois couches du grand cube, de bas en haut ; les cases noires sont les cubes conservés.

![Les trois couches du grand cube : les cubes conservés sont en noir](42032-figure-1.svg)

Chaque couche est lue avec la même orientation, et on l'empile dans l'ordre. On vérifie que, dans chaque couche, chaque ligne et chaque colonne contient au moins un cube noir, et qu'en superposant les trois couches toutes les cases sont noires : les vues de dessus et de dessous sont donc des carrés pleins ; la même vérification se fait pour les quatre autres directions. Les cubes conservés sont aussi d'un seul tenant, collés par une face.

**Conclusion.** On peut enlever au plus $14$ petits cubes.
