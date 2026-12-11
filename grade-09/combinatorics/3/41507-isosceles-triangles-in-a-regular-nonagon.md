---
id: "41507"
title: "Triangles isocèles dans un ennéagone régulier"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, polygone-regulier, triangle, symetrie, disjonction-de-cas]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116885 ; Московская математическая регата, 2012/13, 11 класс, задача 11.2.3"
  url: "https://problems.ru/view_problem_details_new.php?id=116885"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/116885.html"
---

## Statement

Un polygone régulier a $9$ sommets. De combien de façons peut-on choisir $3$ de ses sommets pour qu'ils forment un triangle isocèle (les triangles équilatéraux comptent comme isocèles) ?

## Hints

1. Combien de triangles isocèles ont une base donnée, c'est-à-dire deux sommets donnés comme extrémités de la base ?
2. Le sommet principal est sur la médiatrice de la base. Cette médiatrice est un axe de symétrie du polygone. Combien de sommets du polygone contient-elle ?
3. Attention aux triangles équilatéraux : combien de fois sont-ils comptés si on compte « une base, un sommet principal » ?

## Solution

**Une base, un sommet.** Choisissons deux sommets $A$ et $B$ du polygone pour former la base. Le troisième sommet $C$ du triangle isocèle de base $AB$ doit être à égale distance de $A$ et de $B$ : il est sur la médiatrice de $[AB]$. Cette médiatrice est un axe de symétrie du polygone régulier. Comme $9$ est impair, un tel axe passe par exactement un sommet (et par le milieu du côté opposé). Ce sommet n'est ni $A$ ni $B$. Il y a donc **exactement un** sommet $C$ pour chaque choix de $\{A, B\}$.

Le nombre de choix de deux sommets parmi $9$ est $9 \times 8 : 2 = 36$. Nous obtenons donc $36$ couples « (base, sommet principal) ».

**Les doubles comptages.** Un triangle isocèle non équilatéral a une seule base possible : il est compté une seule fois. Un triangle équilatéral est isocèle de base $AB$, de base $BC$ et de base $CA$ : il est compté trois fois. Dans un ennéagone régulier, les triangles équilatéraux sont ceux dont les sommets sont séparés de $3$ sommets : il y en a $3$ (sommets $0,3,6$ ; $1,4,7$ ; $2,5,8$).

Les $36$ couples contiennent donc chaque triangle équilatéral $3$ fois, soit $9$ couples au total, et $36 - 9 = 27$ triangles isocèles non équilatéraux. 

**Total.** $27 + 3 = 30$.

**Réponse.** Il y a $30$ triangles isocèles.
