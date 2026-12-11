---
id: "41843"
title: "Les billets d'autocar d'Ivanov et de Petrov"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [graphe, degre, parite, chemin-eulerien, raisonnement-par-l-absurde, double-comptage]
adapted_from: null
see_also: ["41822", "41821"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65548 ; Турнир городов, 26-й (2004/05), осенний тур, тренировочный вариант, 8-9 класс, задача 3 (автор Б.Р. Френкин)"
  url: "https://problems.ru/view_problem_details_new.php?id=65548"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65548.html"
---

## Statement

Plusieurs villes sont reliées par des lignes d'autocar (sans arrêt intermédiaire) ; on peut aller de n'importe quelle ville à n'importe quelle autre, éventuellement avec des correspondances. Un billet pour une ligne permet de faire **un** trajet sur cette ligne, dans un sens ou dans l'autre.

Ivanov achète **un** billet pour chaque ligne, Petrov en achète $n$ pour chaque ligne. Tous deux partent de la ville $A$. Ivanov utilise tous ses billets, sans en acheter d'autres, et se retrouve dans une ville $B$ différente de $A$. Petrov voyage un certain temps avec ses billets et arrive dans une ville $X$ dont il ne peut plus repartir sans acheter un nouveau billet.

Démontrer que $X$ est la ville $A$ ou la ville $B$.

## Hints

1. Que dire du nombre de lignes qui aboutissent à une ville $C$ autre que $A$ et $B$, d'après le trajet d'Ivanov ?
2. Combien de billets Petrov a-t-il pour les lignes qui aboutissent à $C$ ?
3. Suppose que Petrov soit bloqué en $C$ : combien de fois est-il entré en $C$, combien de fois en est-il sorti ?

## Solution

Supposons, par l'absurde, que Petrov soit bloqué dans une ville $C$ différente de $A$ et de $B$.

**Les lignes en $C$.** Ivanov a utilisé exactement une fois chaque ligne. Comme $C$ n'est ni son départ ni son arrivée, chaque fois qu'il est entré en $C$ il en est ressorti : le nombre de lignes qui aboutissent à $C$ est donc **pair**, disons $2m$. Petrov a $n$ billets pour chacune, soit $2mn$ billets pour les lignes qui aboutissent à $C$ : un nombre **pair**.

**Les trajets de Petrov en $C$.** Petrov est bloqué en $C$ : il a donc utilisé **tous** les billets des lignes qui aboutissent à $C$ ; chaque trajet utilisant l'un de ces billets part de $C$ ou arrive à $C$. Il y a donc eu $2mn$ passages par $C$ (entrées plus sorties), un nombre **pair**.

D'autre part Petrov est parti de $A \neq C$ et se trouve maintenant en $C$ : il est entré en $C$ une fois de plus qu'il n'en est sorti. Le nombre total d'entrées et de sorties est donc **impair**.

C'est une contradiction.

**Conclusion :** Petrov est bloqué en $A$ ou en $B$.
