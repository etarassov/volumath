---
id: "42101"
title: "Les descendants du roi Gvidon"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [graphe, arbre, double-comptage, denombrement]
adapted_from: null
see_also: ["42102", "42103", "42104"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35362 ; Ivanov S.V., « Математический кружок », глава 5 « Графы », задача 12 (site problems.ru)"
  url: "https://problems.ru/view_problem_details_new.php?id=35362"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35362.html"
---

## Statement

Le roi Gvidon avait $5$ fils. Parmi tous ses descendants (ses fils, puis les fils de ses fils, et ainsi de suite), $100$ ont eu chacun exactement $3$ fils ; tous les autres sont morts sans enfant.

Combien le roi Gvidon a-t-il eu de descendants en tout ?

## Hints

1. Chaque descendant du roi est le fils de quelqu'un. De qui ?
2. Combien de fils ont eu, à eux tous, les $100$ descendants qui ont eu des enfants ? N'oubliez pas les fils du roi lui-même.

## Solution

Chaque descendant du roi est le fils d'une personne bien précise, et cette personne est soit le roi lui-même, soit un autre descendant. Comptons donc les descendants **en les rangeant selon leur père**.

- Les fils du roi : il y en a $5$.
- Les fils des descendants : seuls $100$ descendants ont eu des enfants, chacun exactement $3$ fils, donc $100 \times 3 = 300$ fils.

Tout descendant est dans l'une de ces deux listes, et aucun n'est dans les deux (il n'a qu'un père). Il y a donc

$$5 + 300 = 305$$

descendants.

**Le roi Gvidon a eu $305$ descendants.**

## Going further

Dessinons un point par personne (le roi compris, soit $306$ points) et relions chaque père à chacun de ses fils. On obtient un dessin d'un seul tenant, sans boucle : un **arbre** généalogique. Chaque personne autre que le roi est reliée à son père par exactement un trait : il y a donc $306 - 1 = 305$ traits. Dans un arbre, le nombre de traits est toujours égal au nombre de points moins un.
