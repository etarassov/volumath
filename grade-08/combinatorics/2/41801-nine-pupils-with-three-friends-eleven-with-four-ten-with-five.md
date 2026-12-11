---
id: "41801"
title: "Neuf élèves à trois amis, onze à quatre, dix à cinq"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 12
tags: [parite, graphe, degre, lemme-des-poignees-de-main, double-comptage]
adapted_from: null
see_also: ["41901", "41809"]
same_as: ["0252"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30420 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 6, «Графы-1», задача 7"
  url: "https://problems.ru/view_problem_details_new.php?id=30420"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30420.html"
---

## Statement

Dans une classe de $30$ élèves, l'amitié est réciproque : si Léa est amie avec Hugo, alors Hugo est ami avec Léa.

Peut-il arriver que $9$ élèves aient exactement $3$ amis dans la classe, que $11$ élèves en aient exactement $4$, et que les $10$ derniers en aient exactement $5$ ?

## Hints

1. Imagine que chaque élève écrive sur un papier son nombre d'amis, puis qu'on additionne tous les papiers.
2. Cette somme compte chaque amitié deux fois : une fois pour chacun des deux amis.
3. Calcule la somme et regarde si elle peut être paire.

## Solution

Additionnons les nombres d'amis de tous les élèves. Chaque amitié relie deux élèves : elle est comptée une fois chez chacun d'eux, donc **deux fois** dans la somme. La somme est donc égale à deux fois le nombre d'amitiés, c'est un nombre **pair**.

Calculons la somme pour la classe décrite :
$$9 \times 3 + 11 \times 4 + 10 \times 5 = 27 + 44 + 50 = 121.$$

Ce nombre est impair. C'est impossible.

**Conclusion :** non, cette situation ne peut pas se produire.

*Remarque.* On peut aussi le voir ainsi : il y aurait $9 + 10 = 19$ élèves ayant un nombre impair d'amis, et ce nombre doit toujours être pair (voir l'exercice sur les poignées de main).
