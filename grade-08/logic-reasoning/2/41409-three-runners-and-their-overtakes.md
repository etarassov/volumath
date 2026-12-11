---
id: "41409"
title: "Trois coureurs et leurs dépassements"
grade: 8
theme: logic-reasoning
difficulty: 2
duration_min: 10
tags: [ordre, raisonnement, permutations]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 104073 ; Окружная олимпиада (Москва), 2006, 5 класс, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=104073"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/104073.html"
---

## Statement

Trois coureurs participent à une course. Grégoire part le premier, puis Sacha, et enfin Léna.

À l'arrivée, on apprend que pendant la course Grégoire a dépassé un autre coureur $10$ fois, Léna $6$ fois et Sacha $4$ fois. Les trois coureurs ne se sont jamais trouvés au même endroit au même moment, et ils sont tous arrivés à des moments différents.

Dans quel ordre sont-ils arrivés ?

## Hints

1. Grégoire part en tête. Pour qu'il puisse dépasser quelqu'un $10$ fois, combien de fois a-t-il dû être dépassé lui-même ?
2. Combien de dépassements les deux autres ont-ils faits en tout ?

## Solution

Grégoire part en tête. Chaque fois qu'il dépasse quelqu'un, il faut qu'il ait été dépassé auparavant (sinon il n'y a personne devant lui). Pour réaliser $10$ dépassements, il a donc dû être dépassé au moins $10$ fois.

Or Sacha et Léna n'ont fait à eux deux que $4 + 6 = 10$ dépassements. Ils ont donc tous servi à dépasser Grégoire : Sacha et Léna ne se sont jamais dépassés l'un l'autre, et Grégoire a été dépassé exactement $10$ fois.

Conséquences :

- Sacha et Léna gardent pendant toute la course leur ordre de départ : Sacha devant Léna.
- Grégoire a été dépassé $10$ fois et a dépassé $10$ fois. Chaque dépassement subi le fait reculer d'une place, chaque dépassement réussi le fait avancer d'une place. Il finit donc à la même place qu'au départ : premier.

**Ils sont arrivés dans l'ordre de départ : Grégoire, puis Sacha, puis Léna.**
