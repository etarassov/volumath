---
id: "42024"
title: "Quinze villes, trois compagnies : au moins 21 lignes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, connexite, minimum, construction, double-comptage]
adapted_from: null
see_also: ["42007"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 105148 ; Московская математическая олимпиада, 66-я (2003), 8 класс, задача 5 (Фёдоров Р.М.)"
  url: "https://problems.ru/view_problem_details_new.php?id=105148"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/105148.html"
---

## Statement

Dans un pays, il y a $15$ villes. Certaines sont reliées par des lignes aériennes, qui appartiennent à trois compagnies. On sait que, **même si une compagnie quelconque arrête ses vols**, on peut encore aller de n'importe quelle ville à n'importe quelle autre (avec des escales) avec les lignes des deux autres compagnies.

Quel est le plus petit nombre possible de lignes dans le pays ?

## Hints

1. Notez $a$, $b$, $c$ les nombres de lignes des trois compagnies. Si la compagnie $c$ arrête, combien de lignes faut-il au moins aux deux autres ?
2. Pour relier $15$ villes entre elles, il faut au moins $14$ lignes (voir l'exercice sur les cinquante villes).
3. Pour la construction, pensez à une ville centrale entourée de « triangles ».

## Solution

**Réponse : $21$ lignes.**

*Au moins $21$.* Notons $a$, $b$, $c$ les nombres de lignes des trois compagnies. Pour relier $15$ villes entre elles, il faut au moins $14$ lignes. (Partons d'une ville et ajoutons les autres villes dans l'ordre où l'on les atteint : chacune est atteinte par une nouvelle ligne, soit $14$ lignes distinctes.)

Si la troisième compagnie arrête, il reste les lignes des deux premières, qui relient toutes les villes : $a + b \ge 14$. De même, $b + c \ge 14$ et $a + c \ge 14$. En additionnant :
$$2(a + b + c) \ge 42, \quad\text{donc}\quad a + b + c \ge 21 .$$

*Exactement $21$ est possible.* Choisissons une ville centrale $Z$ et partageons les $14$ autres villes en $7$ paires $\{P_i, Q_i\}$ ($i = 1, \ldots, 7$). Pour chaque paire, on trace un triangle $Z P_i Q_i$ dont les trois côtés sont attribués un à chaque compagnie :

- la compagnie $1$ a les lignes $Z P_i$ ;
- la compagnie $2$ a les lignes $Z Q_i$ ;
- la compagnie $3$ a les lignes $P_i Q_i$.

Chaque compagnie a $7$ lignes, soit $21$ en tout. Si la compagnie $3$ arrête, toutes les villes sont reliées à $Z$ directement. Si la compagnie $1$ arrête, $Z$ est relié à chaque $Q_i$ et $Q_i$ est relié à $P_i$ : tout est encore relié à $Z$. De même si la compagnie $2$ arrête. Dans tous les cas, on peut aller de n'importe quelle ville à n'importe quelle autre en passant par $Z$.

**Conclusion.** Le plus petit nombre de lignes est $21$.
