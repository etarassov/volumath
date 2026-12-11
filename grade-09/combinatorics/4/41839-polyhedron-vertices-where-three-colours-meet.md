---
id: "41839"
title: "Sommets d'un polyèdre où se rencontrent trois couleurs"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, degre, parite, polyedre, coloriage, lemme-des-poignees-de-main, reformulation]
adapted_from: null
see_also: ["7757", "41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 66699 ; Турнир городов, 2017/18 (39-й), весенний тур, базовый вариант, 10-11 классы, задача 5 (авторы Бакаев Е.В., Грибалко А.В., Раскина И.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=66699"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/66699.html"
---

## Statement

Dans chaque sommet d'un polyèdre convexe se rencontrent exactement trois faces. Chaque face est coloriée en rouge, en jaune ou en bleu.

Démontrer que le nombre de sommets où se rencontrent des faces de **trois couleurs différentes** est pair.

## Hints

1. En un sommet, trois arêtes aboutissent. Chaque arête sépare deux faces.
2. Barre les arêtes qui séparent deux faces de la **même couleur**. Combien d'arêtes reste-t-il à chaque sommet, selon les couleurs des trois faces qui s'y rencontrent ?
3. Appuie-toi sur le lemme des poignées de main.

## Solution

Dans un sommet se rencontrent trois faces $F_1$, $F_2$, $F_3$ et trois arêtes ; chaque arête est le bord commun de deux de ces faces ($F_1F_2$, $F_2F_3$ ou $F_1F_3$).

Effaçons toutes les arêtes qui séparent **deux faces de la même couleur**. Regardons ce qui reste en chaque sommet :

- si les trois faces ont trois couleurs **différentes**, aucune arête n'est effacée : il reste **trois** arêtes ;
- si deux faces ont la même couleur et la troisième une autre, une seule arête est effacée (celle entre les deux faces de même couleur) : il reste **deux** arêtes ;
- si les trois faces ont la même couleur, les trois arêtes sont effacées : il en reste **zéro**.

Considérons le réseau formé par les sommets et les arêtes restantes. Un sommet y a un nombre **impair** d'arêtes exactement lorsque trois couleurs s'y rencontrent. Or, d'après le lemme des poignées de main, le nombre de sommets d'où part un nombre impair d'arêtes est **pair** (la somme des nombres d'arêtes est le double du nombre d'arêtes).

**Conclusion :** le nombre de sommets où se rencontrent trois couleurs différentes est pair.
