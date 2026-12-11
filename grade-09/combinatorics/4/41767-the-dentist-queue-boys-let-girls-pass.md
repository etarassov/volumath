---
id: "41767"
title: "La file d'attente chez le dentiste"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [recurrence, maximum, algorithme]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 111804 ; Всероссийская олимпиада по математике, 2008, 4-й вариант, 10 класс, задача 08.4.10.3 (автор М. В. Мурашкин)"
  url: "https://problems.ru/view_problem_details_new.php?id=111804"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/111804.html"
---

## Statement

Trente enfants, garçons et filles, font la queue chez le dentiste. L'horloge indique 8 h 00. Chaque fois qu'une nouvelle minute commence, **chaque garçon qui a une fille juste derrière lui la laisse passer devant** (ils échangent leurs places).

Montrer que les échanges seront terminés avant 8 h 30, heure d'ouverture du cabinet.

## Hints

1. Essayez avec une file de $4$ ou $5$ enfants. Que devient la première fille de la file ?
2. Montrer que, au bout de $n - 1$ minutes, une file de $n$ enfants est « rangée » : toutes les filles devant, tous les garçons derrière.
3. Raisonnez par récurrence sur $n$, en regardant la première fille de la file.

## Solution

On démontre par récurrence que, pour une file de $n$ enfants, au bout de $n - 1$ minutes toutes les filles sont devant tous les garçons. Dans une telle file, plus personne n'a à bouger. Avec $n = 30$, cela donne bien : rien ne bouge plus après $29$ minutes, donc avant 8 h 30.

**$n = 1$.** Un seul enfant : il n'y a aucun échange, c'est vrai.

**De $n - 1$ à $n$.** S'il n'y a que des garçons, il n'y a rien à faire. Sinon, soit $D$ la première fille de la file.

- Si aucun garçon n'est devant $D$, elle est déjà au début et ne bouge jamais ; les autres enfants se comportent comme si $D$ n'existait pas, c'est-à-dire comme une file de $n - 1$ enfants, rangée au bout de $n - 2$ minutes par hypothèse de récurrence. C'est vrai a fortiori au bout de $n - 1$ minutes.
- Si au moins un garçon est devant $D$, alors après la première minute $D$ a avancé d'une place : un garçon est passé derrière elle. À chaque minute suivante, tant qu'il reste un garçon devant elle, $D$ avance encore d'une place. Elle atteint donc le début de la file et n'en bouge plus. Pendant ce temps, les autres filles se déplacent comme si $D$ n'était pas là : $D$ ne peut gêner une fille $D'$ que si $D'$ est juste derrière $D$, mais alors $D$ n'a pas bougé à la minute précédente, ce qui veut dire qu'elle était déjà en tête. Ainsi, en oubliant $D$, les $n - 1$ autres enfants forment une file qui se range en $n - 2$ minutes à partir de la fin de la première minute, donc en $n - 1$ minutes depuis le début. À ce moment-là, $D$ est en tête, suivie de toutes les autres filles, puis des garçons.

La propriété est donc vraie pour tout $n$.

**Conclusion : avec $30$ enfants, la file est rangée au bout de $29$ minutes au plus, donc avant 8 h 30.**
