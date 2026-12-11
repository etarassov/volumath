---
id: "41315"
title: "Les tickets excellents"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, complementaire, principe-multiplicatif, chiffres, paires]
adapted_from: null
see_also: ["41305"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109900 ; Всероссийская олимпиада по математике, 1996, окружной этап, 8 класс, задача 96.4.8.2 (автор Шаповалов А.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=109900"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109900.html"
---

## Statement

Les tickets de bus portent un numéro de six chiffres, de $000000$ à $999999$. Un ticket est dit
**excellent** si deux chiffres voisins de son numéro ont une différence égale à $5$ (par exemple
$172\,849$ est excellent, à cause de $2$ et $7$).

Combien y a-t-il de tickets excellents ?

## Hints

1. Il est plus facile de compter les tickets qui ne sont **pas** excellents.
2. Range les dix chiffres en paires de chiffres qui diffèrent de $5$.
3. Dans un ticket qui n'est pas excellent, une fois le premier chiffre choisi, combien de choix
   reste-t-il pour le deuxième ? Et pour le troisième ?

## Solution

Il y a $10^6$ tickets. Comptons ceux qui **ne sont pas** excellents.

Les chiffres dont la différence vaut $5$ forment cinq paires : $0$ et $5$, $1$ et $6$, $2$ et $7$,
$3$ et $8$, $4$ et $9$. Chaque chiffre a donc exactement **un** « partenaire » à éviter.

Un ticket n'est pas excellent quand chaque chiffre est différent du partenaire du chiffre qui le
précède. On choisit les chiffres de gauche à droite :

- le premier chiffre est quelconque : $10$ choix ;
- le deuxième est n'importe quel chiffre sauf le partenaire du premier : $9$ choix ;
- de même $9$ choix pour le troisième, le quatrième, le cinquième et le sixième.

Il y a donc $10 \times 9^5 = 590\,490$ tickets qui ne sont pas excellents, et

$$10^6 - 10 \times 9^5 = 1\,000\,000 - 590\,490 = 409\,510$$

tickets excellents.

**Il y a $409\,510$ tickets excellents.**
