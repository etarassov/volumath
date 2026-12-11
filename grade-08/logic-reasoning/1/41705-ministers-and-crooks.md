---
id: "41705"
title: "Cent ministres, dont des escrocs"
grade: 8
theme: logic-reasoning
difficulty: 1
duration_min: 10
tags: [principe-des-tiroirs, minimum, raisonnement-par-l-absurde]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65344 ; Заочная олимпиада по теории вероятностей и статистике, 2013, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=65344"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65344.html"
---

## Statement

Le gouvernement d'un pays imaginaire compte $100$ ministres. Certains sont honnêtes, les autres sont des escrocs. On sait que parmi **n'importe quels** $10$ ministres, il y a toujours au moins un escroc.

Quel est le plus petit nombre possible d'escrocs dans ce gouvernement ?

## Hints

1. Combien de ministres honnêtes peut-il y avoir, au plus ?
2. S'il y avait $10$ ministres honnêtes, que se passerait-il si on choisissait exactement ces dix-là ?
3. Vérifiez qu'avec $9$ ministres honnêtes, la condition est bien respectée.

## Solution

Comptons plutôt les ministres honnêtes.

**Il y a au plus $9$ honnêtes.** S'il y en avait $10$ ou plus, on pourrait choisir $10$ ministres honnêtes : dans ce groupe de dix, il n'y aurait aucun escroc, ce qui contredit l'énoncé.

**$9$ honnêtes, c'est possible.** Supposons qu'il y ait exactement $9$ honnêtes et $91$ escrocs. Dans un groupe de $10$ ministres, il ne peut pas y avoir que des honnêtes, puisqu'il n'y en a que $9$. Le groupe contient donc au moins un escroc, et la condition est respectée.

Le nombre d'escrocs est donc au moins $100 - 9 = 91$, et $91$ est possible.

**Réponse : il y a au moins $91$ escrocs, et ce minimum peut être atteint.**
