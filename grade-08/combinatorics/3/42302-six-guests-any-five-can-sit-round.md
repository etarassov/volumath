---
id: "42302"
title: "Six invités, et la table ronde pour six"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [graphe, cycle, principe-des-tiroirs, raisonnement-par-l-absurde, construction]
adapted_from: null
see_also: ["41268"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65073 ; Олимпиада имени Леонарда Эйлера (8 классы), 2-я олимпиада, 2010, задача 6 (Автор: Волченков С.Г.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65073"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65073.html"
---

## Statement

Dans un groupe de six personnes, **n'importe quelles cinq** peuvent s'asseoir autour d'une table ronde de sorte que deux voisins soient toujours des personnes qui se connaissent. (« Se connaître » est réciproque.)

Montrer que les six personnes peuvent alors toutes s'asseoir autour d'une table ronde, de la même façon.

## Hints

1. Combien de personnes chacun connaît-il au minimum ? Raisonnez par l'absurde : que se passe-t-il si quelqu'un en connaît seulement deux ou moins ?
2. Faites asseoir cinq des personnes. Combien de ces cinq le sixième connaît-il ?
3. Autour d'une table à cinq places, peut-on choisir trois personnes dont aucune n'est voisine d'une autre ?

## Solution

**Étape 1 : chacun connaît au moins trois personnes.** Supposons que quelqu'un, $X$, en connaisse au plus deux. Retirons du groupe l'une des personnes que $X$ connaît (ou n'importe quelle personne autre que $X$, si $X$ ne connaît personne). Il reste cinq personnes parmi lesquelles $X$ connaît au plus une personne. Mais ces cinq personnes peuvent, par hypothèse, s'asseoir autour d'une table, et $X$ aurait alors deux voisins qu'il connaît : c'est impossible. Donc chacun connaît au moins trois personnes.

**Étape 2 : on insère le sixième.** Faisons asseoir cinq personnes comme le permet l'hypothèse, et soit $Y$ la sixième. Elle connaît au moins trois des cinq personnes assises. Autour d'une table à cinq places, on ne peut pas choisir trois personnes dont aucune n'est voisine d'une autre : si l'on choisit la place $1$, ses voisines (les places $2$ et $5$) sont exclues, et il ne reste que les places $3$ et $4$, qui sont voisines entre elles. Parmi les trois personnes que $Y$ connaît, il y en a donc deux qui sont voisines à table. On installe $Y$ entre ces deux personnes : elle connaît ses deux nouveaux voisins, et les autres voisinages n'ont pas changé, sauf celui des deux personnes qu'on a séparées, qui ne sont plus voisines. Tous les voisins se connaissent, et les six personnes sont assises. $\blacksquare$
