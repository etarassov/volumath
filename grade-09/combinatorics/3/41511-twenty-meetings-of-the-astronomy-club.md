---
id: "41511"
title: "Vingt séances du club d'astronomie"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, double-comptage, majoration, disjonction-de-cas, principe-des-tiroirs]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 103787 ; Математический праздник, 1994, 7 класс, задача 6 (автор Ковальджи А.К.)"
  url: "https://problems.ru/view_problem_details_new.php?id=103787"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/103787.html"
---

## Statement

Un club d'astronomie s'est réuni $20$ fois dans un collège. À chaque séance, exactement cinq élèves étaient présents, et deux élèves donnés ne se sont jamais retrouvés ensemble à plus d'une séance.

Montrer qu'au total, au moins $20$ élèves différents sont venus au club.

## Hints

1. Combien y a-t-il eu de présences en tout (une présence = un élève à une séance) ?
2. Supposer que chaque élève soit venu au plus quatre fois : combien d'élèves faut-il au moins ?
3. Et si un élève est venu cinq fois ou plus ? Regarder qui il a rencontré à ces séances.

## Solution

**Présences.** À chaque séance il y a $5$ élèves, et il y a $20$ séances : $20 \times 5 = 100$ présences.

**Premier cas : chaque élève est venu au plus $4$ fois.** Alors, avec $100$ présences, il faut au moins $100 : 4 = 25$ élèves, donc au moins $20$.

**Deuxième cas : un élève, Léa, est venue au moins $5$ fois.** Prenons cinq séances auxquelles Léa a assisté. À chacune d'elles, il y avait $4$ autres élèves. Ces autres élèves sont tous différents d'une séance à l'autre : si l'un d'eux était présent à deux de ces séances, Léa et lui se seraient rencontrés deux fois, ce qui est interdit. Il y a donc au moins $5 \times 4 = 20$ élèves différents de Léa, ce qui fait au moins $21$ élèves en tout.

**Conclusion.** Dans les deux cas, il y a au moins $20$ élèves.
