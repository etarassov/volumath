---
id: "41803"
title: "Dix-neuf baronnies voisines"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 12
tags: [parite, graphe, degre, lemme-des-poignees-de-main]
adapted_from: null
see_also: ["41802"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30422 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 6, «Графы-1», задача 9"
  url: "https://problems.ru/view_problem_details_new.php?id=30422"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30422.html"
---

## Statement

Un roi a $19$ barons pour vassaux, chacun possédant une baronnie. Deux baronnies sont voisines lorsqu'elles ont une frontière commune.

Se peut-il que chaque baronnie ait exactement $1$, $5$ ou $9$ baronnies voisines ?

## Hints

1. Additionne les nombres de voisins de toutes les baronnies.
2. Chaque frontière entre deux baronnies est comptée deux fois.
3. Que dire de la somme de $19$ nombres impairs ?

## Solution

Additionnons, pour toutes les baronnies, leur nombre de voisins. Une frontière commune à deux baronnies est comptée une fois pour chacune, donc deux fois : la somme est le double du nombre de frontières, donc **paire**.

Or, si chaque baronnie a $1$, $5$ ou $9$ voisins, on additionne $19$ nombres **impairs**. Une somme d'un nombre impair de nombres impairs est impaire (deux nombres impairs se « regroupent » en un nombre pair, et il en reste un).

La somme serait à la fois paire et impaire : c'est impossible.

**Conclusion :** non, cela ne peut pas arriver.
