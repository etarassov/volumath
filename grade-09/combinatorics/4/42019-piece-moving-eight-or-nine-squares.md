---
id: "42019"
title: "Une pièce qui avance de 8 ou 9 cases sur un échiquier 15 × 15"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, connexite, maximum, construction, echiquier]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65816 ; Турнир городов, 27-й (2005/06), осенний тур, тренировочный вариант, 8-9 класс, задача 4 (Богданов И.И.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65816"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65816.html"
---

## Statement

Sur un échiquier de $15 \times 15$ cases, une pièce peut se déplacer de $8$ ou de $9$ cases, horizontalement ou verticalement. Elle n'a pas le droit de passer deux fois par la même case. On peut la poser au départ sur la case de son choix.

Quel est le plus grand nombre de cases que la pièce peut parcourir ?

## Hints

1. Numérotez les lignes et les colonnes de $1$ à $15$. Que se passe-t-il dans la colonne $8$ (la colonne du milieu) ? Peut-on y entrer, en sortir ?
2. Montrez que les cases se répartissent en groupes entre lesquels la pièce ne peut pas passer, et trouvez le plus gros groupe.
3. Pour la construction, regardez les déplacements possibles le long d'une seule ligne : $7 \to 15 \to 6 \to 14 \to \cdots$

## Solution

**Réponse : $196$ cases.**

Numérotons les lignes et les colonnes de $1$ à $15$, et repérons une case par (ligne, colonne).

*Le milieu est à part.* Un déplacement horizontal change la colonne de $8$ ou de $9$ : de la colonne $8$, on irait en colonne $0$, $-1$, $16$ ou $17$, qui n'existent pas ; et pour arriver en colonne $8$ il faudrait partir de ces colonnes inexistantes. Donc **la pièce ne peut jamais entrer dans la colonne $8$ ni la quitter par un déplacement horizontal**. De même pour la ligne $8$ avec les déplacements verticaux.

Les cases se répartissent donc en quatre groupes, entre lesquels aucun déplacement n'est possible :

- la case centrale $(8, 8)$, seule ;
- les $14$ autres cases de la colonne $8$ : on ne peut y aller que verticalement, et on y reste ;
- les $14$ autres cases de la ligne $8$, de même ;
- les $14 \times 14 = 196$ cases dont ni la ligne ni la colonne n'est $8$ : un déplacement horizontal ne les mène jamais en colonne $8$, un déplacement vertical jamais en ligne $8$.

Le plus gros groupe a $196$ cases, donc la pièce ne peut pas parcourir plus de $196$ cases.

*Il est possible de les parcourir toutes.* Le long d'une ligne (ou d'une colonne) sans le numéro $8$, considérons la suite de $14$ numéros
$$7,\ 15,\ 6,\ 14,\ 5,\ 13,\ 4,\ 12,\ 3,\ 11,\ 2,\ 10,\ 1,\ 9 .$$
Chaque numéro se déduit du précédent en ajoutant $8$ ou en retranchant $9$ : c'est un parcours autorisé qui passe une fois par chacun des $14$ numéros autres que $8$, de $7$ jusqu'à $9$. Appelons-le le **parcours $S$**.

On parcourt les $196$ cases ainsi : on commence dans la colonne $7$, ligne $7$, et on monte et descend la colonne $7$ en suivant le parcours $S$ pour les lignes, ce qui arrive en ligne $9$. On fait alors un déplacement horizontal vers la colonne suivante du parcours $S$ (de $7$ vers $15$, déplacement de $8$), puis on parcourt cette colonne en suivant $S$ à l'envers pour les lignes, de la ligne $9$ à la ligne $7$. On fait un déplacement horizontal vers la colonne suivante de $S$ (de $15$ vers $6$ : déplacement de $9$), et on recommence en alternant. Les colonnes sont visitées dans l'ordre $S$, chacune une seule fois, et dans chacune on visite les $14$ lignes autres que la ligne $8$ : on parcourt en tout $14 \times 14 = 196$ cases, sans jamais repasser sur l'une d'elles.

**Conclusion.** La pièce peut parcourir au plus $196$ cases, et elle peut y arriver.
