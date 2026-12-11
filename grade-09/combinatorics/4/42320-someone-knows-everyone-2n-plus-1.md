---
id: "42320"
title: "Quelqu'un qui connaît tout le monde, avec 2n + 1 personnes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 20
tags: [graphe, construction, recurrence, ensembles]
adapted_from: null
see_also: []
same_as: ["12005"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109750 ; Всероссийская олимпиада по математике, 2001, окружной этап, 9 класс, задача 01.5.9.6 (Автор: Берлов С.Л.)"
  url: "https://problems.ru/view_problem_details_new.php?id=109750"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/109750.html"
---

## Statement

Dans un groupe de $2n + 1$ personnes, « se connaître » est réciproque, et l'on sait que : **pour tout groupe de $n$ personnes, il existe une personne en dehors de ce groupe qui les connaît toutes les $n$**.

Montrer qu'il y a dans ce groupe une personne qui connaît tout le monde.

## Hints

1. Il y a certainement deux personnes qui se connaissent. En appliquant l'hypothèse à un groupe de $n$ personnes qui contient ces deux-là, que trouve-t-on ?
2. Montrez, de proche en proche, qu'il existe $k$ personnes qui se connaissent toutes deux à deux, pour $k = 1, 2, \ldots, n + 1$.
3. Quand vous avez $n + 1$ personnes qui se connaissent toutes, appliquez l'hypothèse aux $n$ autres.

## Solution

**Étape 1 : on construit $n + 1$ personnes qui se connaissent toutes deux à deux.** Une personne seule est un groupe de $k = 1$ personne qui se connaissent toutes (trivialement). Supposons avoir trouvé $k \leq n$ personnes qui se connaissent deux à deux. Complétons-les, avec d'autres personnes quelconques, en un groupe de **exactement $n$ personnes** (possible car $k \leq n$ et il y a $2n + 1$ personnes). Par hypothèse, il existe une personne en dehors de ce groupe qui connaît les $n$ personnes du groupe, donc en particulier nos $k$ personnes. Elle s'ajoute à elles : on obtient $k + 1$ personnes qui se connaissent deux à deux.

En répétant, on arrive à $n + 1$ personnes $A_1, \ldots, A_{n+1}$ qui se connaissent toutes deux à deux.

**Étape 2 : conclusion.** Les $n$ autres personnes forment un groupe de $n$ personnes. Par hypothèse, une personne en dehors de ce groupe les connaît toutes : c'est l'une des $A_i$. Or $A_i$ connaît aussi les $n$ autres personnes $A_j$ ($j \neq i$). Elle connaît donc les $n + n = 2n$ autres personnes : **elle connaît tout le monde.** $\blacksquare$
