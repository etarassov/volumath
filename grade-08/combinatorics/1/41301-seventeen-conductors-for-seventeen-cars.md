---
id: "41301"
title: "Dix-sept contrôleurs pour dix-sept wagons"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, permutations, factorielle, principe-multiplicatif]
adapted_from: null
see_also: ["41302"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задачи 60370 и 60371 ; Алфутова Н.Б., Устинов А.В. «Алгебра и теория чисел», МЦНМО, 2002, задачи 02.036 и 02.037"
  url: "https://problems.ru/view_problem_details_new.php?id=60370"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60370.html"
---

## Statement

a) Un train de voyageurs compte $17$ wagons, et $17$ contrôleurs doivent s'en partager la
surveillance : chaque wagon reçoit exactement un contrôleur. De combien de façons peut-on
répartir les contrôleurs dans les wagons ?

b) On appelle **permutation** d'un ensemble de $n$ objets une façon de les ranger les uns après
les autres sur une ligne. Montrer que le nombre de permutations de $n$ objets est égal à

$$n! = 1 \times 2 \times 3 \times \cdots \times n$$

(on lit « factorielle $n$ »).

## Hints

1. Commence par le wagon numéro $1$ : combien de contrôleurs peuvent y monter ?
2. Une fois ce wagon pourvu, combien de choix reste-t-il pour le wagon numéro $2$ ?
3. Les choix se font l'un après l'autre et leur nombre diminue de $1$ à chaque étape : on
   multiplie.

## Solution

**a)** On remplit les wagons dans l'ordre.

- Pour le wagon $1$, on peut choisir n'importe lequel des $17$ contrôleurs.
- Pour le wagon $2$, il en reste $16$, quel que soit le choix fait pour le wagon $1$.
- Pour le wagon $3$, il en reste $15$, et ainsi de suite, jusqu'au wagon $17$, pour lequel il
  ne reste qu'un seul contrôleur.

À chaque choix du wagon $1$ correspondent $16$ choix pour le wagon $2$, donc il y a
$17 \times 16$ façons de pourvoir les deux premiers wagons, et ainsi de suite (principe
multiplicatif). Le nombre total de répartitions est

$$17 \times 16 \times 15 \times \cdots \times 2 \times 1 = 17! = 355\,687\,428\,096\,000.$$

**Il y a $17!$ répartitions, soit environ $\text{3,6} \times 10^{14}$.**

**b)** C'est le même raisonnement avec $n$ places au lieu de $17$ wagons. Pour la première place
on a $n$ choix, pour la deuxième $n - 1$ (un objet est déjà placé), pour la troisième $n - 2$, …,
pour la dernière un seul. Le nombre de rangements est donc

$$n \times (n-1) \times \cdots \times 2 \times 1 = n!.$$

On remarque que la question a) était exactement ce calcul pour $n = 17$ : répartir les
contrôleurs dans les wagons numérotés de $1$ à $17$, c'est ranger les $17$ contrôleurs dans un
certain ordre.
