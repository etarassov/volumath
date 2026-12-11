---
id: "42319"
title: "Quinze segments, trois couleurs"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, coloriage, raisonnement-par-l-absurde, parite, cycle-impair]
adapted_from: null
see_also: ["41775"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109490 ; Московская математическая олимпиада, 70-я, 2007, 10 класс, задача 2 (Автор: Пушкарев И.А.)"
  url: "https://problems.ru/view_problem_details_new.php?id=109490"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/109490.html"
---

## Statement

La figure ci-dessous est formée de $15$ segments : les cinq côtés d'un pentagone, cinq segments qui joignent chacun un sommet du pentagone à un point de l'étoile intérieure, et les cinq segments de l'étoile à cinq branches.

![Un pentagone, une étoile à cinq branches et cinq segments qui les relient.](42319-figure-1.svg)

Peut-on colorier ces $15$ segments avec trois couleurs de façon que deux segments de la même couleur n'aient jamais d'extrémité commune ?

## Hints

1. En chaque point d'extrémité, combien de segments se rejoignent ? Que dire de leurs couleurs ?
2. Choisissez un côté du pentagone, par exemple bleu. Regardez ce qui se passe aux extrémités des deux segments qui en partent vers l'étoile.
3. Montrez que chaque couleur utilisée sur le pentagone apparaît au moins deux fois sur l'étoile.

## Solution

**Non, c'est impossible.** Appelons $A, B, C, D, E$ les sommets du pentagone (dans l'ordre) et $A', B', C', D', E'$ les cinq extrémités des segments de l'étoile qui leur sont reliées : $A$ est relié à $A'$, etc., et l'étoile joint $A'$ à $C'$, $C'$ à $E'$, $E'$ à $B'$, $B'$ à $D'$ et $D'$ à $A'$.

En chacun des dix points, trois segments se rejoignent. Si le coloriage est correct, **ces trois segments ont trois couleurs différentes**, c'est-à-dire qu'on y trouve chacune des trois couleurs exactement une fois.

**Une couleur présente sur le pentagone apparaît au moins deux fois sur l'étoile.** Supposons que le côté $AB$ soit bleu. Les segments $AA'$ et $BB'$ ne sont pas bleus (ils ont une extrémité commune avec $AB$). En $A'$, les trois segments portent les trois couleurs, y compris le bleu, qui n'est pas sur $AA'$ : il y a donc un segment bleu de l'étoile qui part de $A'$. De même, il y a un segment bleu de l'étoile qui part de $B'$. Ces deux segments sont différents, car $A'$ et $B'$ ne sont pas reliés par un segment de l'étoile. L'étoile contient donc au moins **deux segments bleus**.

**Conclusion.** Regardons les couleurs des côtés du pentagone.

- Si le pentagone n'utilise qu'une seule couleur, deux côtés voisins auraient une extrémité commune et la même couleur : impossible.
- S'il n'utilise que deux couleurs, elles alternent le long des côtés (deux côtés voisins ont des couleurs différentes). Mais cinq est impair : en faisant le tour on retomberait sur deux côtés voisins de la même couleur. Impossible aussi.
- S'il utilise les trois couleurs, chacune apparaît au moins deux fois sur l'étoile, ce qui fait au moins $3 \times 2 = 6$ segments de l'étoile. Or l'étoile n'en a que $5$. Impossible.

Dans tous les cas, le coloriage n'existe pas. $\blacksquare$
