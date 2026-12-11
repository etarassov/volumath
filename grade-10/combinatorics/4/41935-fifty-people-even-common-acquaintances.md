---
id: "41935"
title: "Parmi cinquante personnes, deux ont un nombre pair de connaissances communes"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, degre, parite, lemme-des-poignees-de-main, disjonction-de-cas, demonstration]
adapted_from: null
see_also: ["8869", "41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98270 ; Турнир городов, 16-й (1994/1995), весенний тур, основной вариант, 10-11 класс, задача 7 ; журнал «Квант», 1995, № 3, задача М1500 (автор Токарев С.И.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98270"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98270.html"
---

## Statement

Parmi $50$ personnes, certaines se connaissent (la connaissance est réciproque). Montrer qu'il existe deux personnes qui ont un nombre **pair** (éventuellement $0$) de connaissances communes parmi les $48$ autres.

## Hints

1. Choisis une personne $A$, et appelle $N$ le groupe de ses connaissances. Si $B$ est dans $N$, que sont les connaissances communes de $A$ et de $B$ ?
2. Si $N$ a un nombre impair de personnes, que peut-on dire des nombres de connaissances des membres de $N$ à l'intérieur de $N$ ? (Pense au lemme des poignées de main.)
3. Reste le cas où ce n'est pas le cas pour aucun choix de $A$ : tout le monde a un nombre pair de connaissances. Regarde alors le groupe $M$ de ceux que $A$ ne connaît pas.
4. Que dire de $M$, en tant que nombre de personnes ?

## Solution

On rappelle le **lemme des poignées de main** : dans un groupe de personnes, le nombre de personnes qui ont un nombre impair de connaissances **à l'intérieur du groupe** est pair. En particulier, dans un groupe qui compte un nombre **impair** de personnes, il y a au moins une personne qui a un nombre **pair** de connaissances à l'intérieur du groupe.

Choisissons une personne $A$. Soit $N$ le groupe des personnes que $A$ connaît, et $M$ le groupe des $49 - |N|$ autres personnes (ni $A$, ni dans $N$).

**Premier cas : pour au moins une personne $A$, le groupe $N$ compte un nombre impair de personnes.** D'après le lemme, il existe $B$ dans $N$ qui a un nombre pair de connaissances dans $N$. Les connaissances communes de $A$ et de $B$ sont les personnes de $N$ que $B$ connaît (la personne $A$ n'est pas dans $N$) : il y en a un nombre **pair**. Le couple $(A, B)$ convient.

**Deuxième cas : pour chaque personne, le nombre de ses connaissances est pair.** Choisissons une personne $A$. Le groupe $N$ compte un nombre pair de personnes, donc $M$ en compte $49 - |N|$, un nombre **impair**. D'après le lemme, il existe $C$ dans $M$ qui a un nombre pair de connaissances dans $M$. Comme $C$ a, dans l'ensemble des $50$ personnes, un nombre **pair** de connaissances, et que $C$ ne connaît pas $A$, le nombre de ses connaissances dans $N$ est lui aussi pair (pair moins pair). Les connaissances communes de $A$ et de $C$ sont exactement les connaissances de $C$ dans $N$ : il y en a un nombre **pair**. Le couple $(A, C)$ convient.

**Conclusion.** Dans les deux cas, on trouve deux personnes qui ont un nombre pair de connaissances communes.

## Going further

Montre que l'énoncé est faux pour $3$ personnes qui se connaissent toutes deux à deux. À quel endroit la preuve utilise-t-elle que $50$ est un nombre pair ?
