---
id: "41532"
title: "En combien de parties les diagonales découpent-elles un polygone ?"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [denombrement, diagonales, polygone, recurrence, combinaisons]
adapted_from: null
see_also: ["41510", "41404"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 76445 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 3, задача 02.089 ; Прасолов В.В., «Задачи по планиметрии», 2001, гл. 27, § 2"
  url: "https://problems.ru/view_problem_details_new.php?id=76445"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/76445.html"
---

## Statement

On trace toutes les diagonales d'un polygone convexe à $n$ côtés ($n \geqslant 4$). On suppose que trois diagonales ne passent jamais par un même point intérieur.

En combien de parties les diagonales découpent-elles le polygone ?

## Hints

1. Essayer pour $n = 4$ et $n = 5$ : on trouve $4$ et $11$.
2. Tracer les diagonales une par une. Quand on trace une nouvelle diagonale qui croise $m$ diagonales déjà tracées, de combien le nombre de parties augmente-t-il ?
3. Chaque diagonale ajoute $1$, et chaque croisement ajoute $1$. Combien de diagonales ? Combien de croisements ? Pour les croisements, relire l'exercice sur les diagonales qui se coupent : quatre sommets déterminent un croisement.

## Solution

**Ajouter une diagonale.** Traçons les diagonales l'une après l'autre. Quand on trace une nouvelle diagonale qui coupe $m$ diagonales déjà tracées, ces $m$ points la partagent en $m + 1$ segments, et chaque segment partage en deux une partie existante. Le nombre de parties augmente donc de $m + 1$.

**Bilan.** Chaque diagonale ajoute $1$ partie ; de plus, chaque point de croisement ajoute $1$ partie, au moment où on trace la seconde des deux diagonales qui s'y croisent. Au départ, le polygone est en une seule partie. Donc
$$\text{nombre de parties} = 1 + (\text{nombre de diagonales}) + (\text{nombre de points de croisement}).$$

**Les diagonales.** Il y en a $\frac{n(n-3)}{2}$ (chaque sommet est relié à $n - 3$ autres sommets, et chaque diagonale est comptée deux fois).

**Les croisements.** Deux diagonales qui se coupent à l'intérieur ont quatre extrémités distinctes ; réciproquement, quatre sommets donnent un quadrilatère convexe dont les deux diagonales se croisent. Comme trois diagonales ne sont jamais concourantes, il y a autant de points de croisement que de choix de quatre sommets : $\binom{n}{4} = \frac{n(n-1)(n-2)(n-3)}{24}$.

**Résultat.**
$$\text{nombre de parties} = \frac{n(n-1)(n-2)(n-3)}{24} + \frac{n(n-3)}{2} + 1.$$
Pour $n = 4$ : $1 + 2 + 1 = 4$. Pour $n = 5$ : $5 + 5 + 1 = 11$. Pour $n = 6$ : $15 + 9 + 1 = 25$ (si les trois grandes diagonales ne passent pas par un même point). Pour $n = 7$ : $35 + 14 + 1 = 50$.

## Going further

Cette quantité s'écrit aussi $\binom{n}{4} + \binom{n-1}{2}$. Est-ce un hasard ? Pourquoi $\frac{n(n-3)}{2} + 1 = \binom{n-1}{2}$ ?
