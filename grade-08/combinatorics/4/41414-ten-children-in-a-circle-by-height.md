---
id: "41414"
title: "Dix enfants en cercle à ranger par taille"
grade: 8
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [permutations, ordre, construction, majoration, cercle]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 66107 ; Турнир городов, 38-й турнир (2016/17), весенний тур, базовый вариант, 10-11 класс, задача 4 (автор Е.В. Бакаев)"
  url: "https://problems.ru/view_problem_details_new.php?id=66107"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/66107.html"
---

## Statement

$10$ enfants de tailles toutes différentes forment une ronde. De temps en temps, l'un d'eux quitte sa place et va s'insérer ailleurs, entre deux autres enfants ; on appelle cela un **déplacement**.

Les enfants veulent se retrouver rangés par taille croissante dans le sens des aiguilles d'une montre, du plus petit au plus grand (le plus grand se retrouve donc à côté du plus petit).

Quel est le plus petit nombre de déplacements qui suffit toujours, quelle que soit la ronde de départ ?

## Hints

1. Numérote les enfants de $1$ (le plus petit) à $10$ (le plus grand). Ceux qui ne se déplacent jamais restent dans le même ordre autour de la ronde.
2. Si la ronde de départ est dans l'ordre inverse, que dire de trois enfants qui ne bougent jamais ?
3. Pour l'exemple : laisse $1$ et $2$ immobiles, et déplace les autres un par un.

## Solution

Numérotons les enfants de $1$ à $10$ par taille croissante.

**Huit déplacements suffisent.** Laissons $1$ et $2$ à leur place. Déplaçons $3$ pour le placer juste après $2$ (dans le sens des aiguilles d'une montre), puis $4$ juste après $3$, puis $5$ juste après $4$, et ainsi de suite jusqu'à $10$. Cela fait $8$ déplacements. À la fin, en partant de $1$ dans le sens des aiguilles d'une montre, on lit $2, 3, \ldots, 10$ puis on revient à $1$ : la ronde est rangée.

(Juste après le déplacement de $k$, les enfants $2, 3, \ldots, k$ se suivent dans le bon ordre ; à la fin, il ne reste plus que $1$ entre $10$ et $2$.)

**Sept déplacements ne suffisent pas toujours.** Partons de la ronde rangée dans l'ordre **inverse** : dans le sens des aiguilles d'une montre, on lit $10, 9, 8, \ldots, 1$.

Avec $7$ déplacements au plus, au moins $10 - 7 = 3$ enfants ne bougent jamais. Les enfants qui ne bougent pas gardent leur ordre relatif autour de la ronde : quand d'autres partent ou arrivent, cela ne change pas l'ordre dans lequel on rencontre ces trois-là en tournant.

Soient $a < b < c$ trois enfants immobiles. Au départ, dans le sens des aiguilles d'une montre, on les rencontre dans l'ordre $c, b, a$ (puis on revient à $c$). À la fin, dans la ronde rangée, on doit les rencontrer dans l'ordre $a, b, c$. Or, autour d'un cercle, l'ordre $c, b, a$ est l'ordre $a, c, b$ lu à partir de $a$, qui n'est pas $a, b, c$. Contradiction.

Il faut donc au moins $8$ déplacements dans ce cas.

**Réponse : $8$ déplacements.**
