---
id: "41241"
title: "Les numéros dont les deux moitiés ont même somme"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, disjonction-de-cas, somme-des-chiffres, chiffres, somme-de-carres]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78132 ; Московская математическая олимпиада, 1958 (7-й класс, 1-й тур, задача 3)"
  url: "https://problems.ru/view_problem_details_new.php?id=78132"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78132.html"
---

## Statement

Combien existe-t-il de numéros à quatre chiffres (de $0001$ à $9999$) dans lesquels la somme des deux
premiers chiffres est égale à la somme des deux derniers ?

(Par exemple $2314$ et $0505$ conviennent, car $2 + 3 = 1 + 4$ et $0 + 5 = 0 + 5$ ; $1346$ ne
convient pas. Les zéros du début sont permis.)

## Hints

1. Fixe la valeur commune $s$ de la somme des deux premiers chiffres et de la somme des deux derniers. Combien de valeurs $s$ possibles ?
2. Pour une valeur $s$ donnée, combien de façons d'écrire deux chiffres $\overline{ab}$ avec $a + b = s$ ? Les deux moitiés du numéro se choisissent indépendamment.
3. Le nombre de façons $c_s$ vaut $s + 1$ si $s \leq 9$, et $19 - s$ si $s \geq 10$.

## Solution

Notons $s$ la valeur commune des deux sommes. Un numéro est formé de deux « moitiés » $\overline{ab}$
et $\overline{cd}$ de deux chiffres, avec $a + b = c + d = s$.

**Combien de couples $(a, b)$ de somme $s$ ?** Appelons $c_s$ ce nombre.

- Si $0 \leq s \leq 9$ : $a$ peut valoir $0, 1, \ldots, s$, et $b = s - a$ est alors un chiffre. Donc $c_s = s + 1$.
- Si $10 \leq s \leq 18$ : il faut $b = s - a \leq 9$, donc $a \geq s - 9$, et $a \leq 9$ : $a$ prend les valeurs $s - 9, \ldots, 9$, soit $c_s = 19 - s$ valeurs.

On obtient $c_0 = 1, c_1 = 2, \ldots, c_9 = 10, c_{10} = 9, \ldots, c_{18} = 1$.

**Combien de numéros pour une somme $s$ donnée ?** On choisit la première moitié de $c_s$ façons,
la seconde de $c_s$ façons, indépendamment : $c_s^2$ numéros.

**Total.** En ajoutant sur toutes les valeurs de $s$ :
$$c_0^2 + c_1^2 + \cdots + c_{18}^2 = 1^2 + 2^2 + \cdots + 9^2 + 10^2 + 9^2 + \cdots + 1^2 .$$
Or $1^2 + 2^2 + \cdots + 9^2 = 285$, donc la somme vaut $285 + 100 + 285 = 670$.

Mais cette somme compte aussi le numéro $0000$ (somme $s = 0$), qui n'est pas dans l'énoncé :
on le retire.

**Il y a $669$ tels numéros.**
