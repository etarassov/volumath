---
id: "41531"
title: "Dix-huit équipes et huit journées"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, double-comptage, tournoi, raisonnement-par-l-absurde, majoration]
adapted_from: null
see_also: ["41913"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116891 ; Московская математическая регата, 2012/13, 11 класс, задача 11.4.3"
  url: "https://problems.ru/view_problem_details_new.php?id=116891"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/116891.html"
---

## Statement

$18$ équipes participent à un championnat de football. Pour l'instant, $8$ journées ont été jouées : à chaque journée, les équipes sont réparties en paires et les deux équipes de chaque paire se rencontrent ; deux équipes ne se rencontrent jamais deux fois.

Est-il vrai qu'on peut trouver trois équipes parmi lesquelles aucun match n'a encore eu lieu ?

## Hints

1. Choisir une équipe $A$. Avec combien d'équipes a-t-elle déjà joué ? Il reste combien d'équipes ?
2. Si parmi ces équipes restantes deux n'ont pas encore joué ensemble, c'est gagné. Sinon, que dire d'elles ?
3. Combien de matchs entre ces équipes restantes, au plus, une journée peut-elle contenir ?

## Solution

**Réponse : oui.**

Choisissons une équipe $A$. Après $8$ journées, elle a joué contre $8$ équipes, donc il y a $17 - 8 = 9$ équipes qui n'ont pas joué contre $A$.

**Premier cas.** Parmi ces $9$ équipes, deux, $B$ et $C$, n'ont pas encore joué l'une contre l'autre. Alors $A$, $B$, $C$ sont trois équipes entre lesquelles aucun match n'a eu lieu.

**Second cas.** Parmi ces $9$ équipes, toutes les paires ont déjà joué. Cela fait $\frac{9 \times 8}{2} = 36$ matchs entre ces $9$ équipes. Or, à chaque journée, les $9$ équipes sont réparties en paires, et un groupe de $9$ équipes contient au plus $4$ paires (une équipe reste seule). Elles ne peuvent donc disputer entre elles que $4$ matchs par journée, soit au plus $8 \times 4 = 32$ matchs en $8$ journées. Or $32 < 36$ : ce cas est impossible.

**Conclusion.** Seul le premier cas est possible : il existe trois équipes qui n'ont encore joué aucun match entre elles.
