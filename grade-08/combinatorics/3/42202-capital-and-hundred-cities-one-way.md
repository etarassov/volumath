---
id: "42202"
title: "Une capitale que l'on ne peut pas atteindre"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, double-comptage, graphe-oriente, degre, demonstration]
adapted_from: null
see_also: ["42201"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30820 ; книга Автор Генкин С.А., Итенберг И.В., Фомин Д.В. Год издания 1994 Название Ленинградские математические кружки глава Номер 13 Название Графы-2 задача Номер 042 ; hypothèse « au plus une route entre deux villes » ajoutée à l'énoncé, nécessaire à la preuve"
  url: "https://problems.ru/view_problem_details_new.php?id=30820"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30820.html"
---
## Statement

Un pays compte une capitale et $100$ autres villes. Certaines villes (la capitale comprise) sont reliées par des routes à sens unique ; deux villes données sont reliées par **au plus une route**.

De chaque ville autre que la capitale partent $20$ routes, et dans chacune de ces villes arrivent $21$ routes.

Montrer qu'on ne peut aller en capitale depuis aucune ville.

## Hints

1. Comme dans l'exercice des lacs : le nombre total de routes qui partent des villes est égal au nombre total de routes qui arrivent dans les villes.
2. Appelle $a$ le nombre de routes qui arrivent dans la capitale et $b$ le nombre de celles qui en partent. Écris les deux comptages.
3. Combien de routes peuvent partir de la capitale, au maximum, sachant que deux villes sont reliées par au plus une route ? Une ville qui envoie une route vers la capitale ne peut pas en recevoir une de la capitale.
4. Si aucune route n'arrive dans la capitale, peut-on y arriver ?

## Solution

Notons $a$ le nombre de routes qui arrivent dans la capitale et $b$ le nombre de routes qui en partent.

**Deux comptages du nombre total de routes.**

- Par les villes d'arrivée : $21 \times 100 + a = 2100 + a$.
- Par les villes de départ : $20 \times 100 + b = 2000 + b$.

Ces deux nombres sont égaux, donc $b = 100 + a$.

**Une borne sur $b$.** Les routes qui partent de la capitale vont vers les $100$ autres villes. Parmi elles, $a$ villes envoient déjà une route vers la capitale ; comme deux villes sont reliées par au plus une route, la capitale ne peut pas leur en envoyer une aussi. Donc $b \le 100 - a$.

**Conclusion.** On a $100 + a = b \le 100 - a$, donc $2a \le 0$, donc $a = 0$.

Aucune route n'arrive dans la capitale. Or pour entrer dans la capitale il faut emprunter une route qui y arrive. On ne peut donc y aller depuis aucune ville.
