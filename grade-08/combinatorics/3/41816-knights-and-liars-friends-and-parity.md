---
id: "41816"
title: "Chevaliers et menteurs, amis et pairs"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [parite, graphe, degre, lemme-des-poignees-de-main, logique]
adapted_from: null
see_also: ["41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65661 ; Московская математическая регата, 2015/16, 7 класс, задача 7.3.3"
  url: "https://problems.ru/view_problem_details_new.php?id=65661"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65661.html"
---

## Statement

Sur une île vivent des chevaliers, qui disent toujours la vérité, et des menteurs, qui mentent toujours. L'amitié est réciproque. Chaque habitant a fait les deux déclarations suivantes :

1. « Parmi mes amis, il y a un nombre impair de chevaliers » ;
2. « Parmi mes amis, il y a un nombre pair de menteurs ».

Le nombre d'habitants de l'île est-il pair ou impair ?

## Hints

1. Que peut-on dire de l'habitant qui fait ces deux déclarations s'il est chevalier ? S'il est menteur ?
2. Dans chaque cas, combien d'amis a-t-il : un nombre pair ou impair ?
3. Applique le lemme des poignées de main : le nombre de personnes ayant un nombre impair d'amis est pair.

## Solution

**Un chevalier** dit vrai deux fois : il a un nombre impair d'amis chevaliers et un nombre pair d'amis menteurs. Son nombre total d'amis est « impair + pair », donc **impair**.

**Un menteur** a ses deux déclarations fausses : il a un nombre **pair** d'amis chevaliers et un nombre **impair** d'amis menteurs. Son nombre total d'amis est « pair + impair », donc aussi **impair**.

Ainsi, **chaque** habitant a un nombre impair d'amis. Or le nombre d'habitants ayant un nombre impair d'amis est toujours pair (lemme des poignées de main : la somme des nombres d'amis est le double du nombre d'amitiés, donc paire, et une somme de nombres impairs n'est paire que s'il y en a un nombre pair).

**Conclusion :** le nombre d'habitants de l'île est pair.
