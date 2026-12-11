---
id: "41912"
title: "Les vingt-quatre souris et la réserve de fromage"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [double-comptage, divisibilite, raisonnement-par-l-absurde, graphe]
adapted_from: null
see_also: ["41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 104078 ; Окружная олимпиада (Москва), 2006, 6 класс, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=104078"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/104078.html"
---

## Statement

Dans un terrier vit une famille de $24$ souris. Chaque nuit, exactement quatre d'entre elles vont à la réserve chercher du fromage.

Peut-il arriver qu'au bout d'un certain temps, chaque souris soit allée à la réserve avec chacune des autres souris **exactement une fois** ?

## Hints

1. Regarde une souris. Chaque nuit où elle va à la réserve, avec combien d'autres souris y va-t-elle ?
2. Avec combien de souris différentes doit-elle être allée à la réserve en tout ?
3. Que dire de la division de ce nombre par le nombre trouvé à l'indication 1 ?

## Solution

**Non, c'est impossible.**

Regardons une souris. Chaque nuit où elle va à la réserve, elle y retrouve exactement $3$ autres souris. Si, après un certain nombre de nuits, elle est allée à la réserve avec chacune des $23$ autres souris une seule fois, alors les $23$ autres souris se sont réparties en groupes de $3$, une fois par nuit passée à la réserve : le nombre $23$ devrait être un multiple de $3$.

Or $23 = 3 \times 7 + 2$ n'est pas un multiple de $3$. Aucune souris ne peut donc rencontrer chacune des autres exactement une fois.

**Conclusion.** Cette situation ne peut pas se produire.

## Going further

Avec $7$ souris, dont $3$ vont à la réserve chaque nuit, c'est possible : on peut organiser $7$ nuits pour que chaque paire de souris se retrouve exactement une fois. Trouve comment.
