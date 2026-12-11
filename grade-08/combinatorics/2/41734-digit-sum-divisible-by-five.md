---
id: "41734"
title: "Une somme des chiffres divisible par 5"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [somme-des-chiffres, regroupement, denombrement, divisibilite]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98333 ; Турнир городов, XVIII турнир (1996/1997), весенний тур, тренировочный вариант, 8-9 класс, задача 1 (автор А. И. Галочкин)"
  url: "https://problems.ru/view_problem_details_new.php?id=98333"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98333.html"
---

## Statement

Combien d'entiers de $1$ à $1997$ ont une somme des chiffres divisible par $5$ ?

## Hints

1. Regardez dix nombres consécutifs, de $\ldots 0$ à $\ldots 9$, par exemple de $1230$ à $1239$. Que font leurs sommes des chiffres ?
2. Parmi dix entiers consécutifs, combien sont divisibles par $5$ ?
3. Découpez les nombres de $0$ à $1999$ en paquets de dix, puis corrigez pour les nombres en trop.

## Solution

Prenons dix nombres consécutifs qui vont d'un nombre terminé par $0$ jusqu'au nombre terminé par $9$, par exemple $1230, 1231, \ldots, 1239$. Seul le chiffre des unités change, de $0$ à $9$ : les sommes des chiffres sont dix entiers consécutifs. Parmi dix entiers consécutifs, exactement deux sont divisibles par $5$.

Les nombres de $0$ à $1999$ se rangent en $200$ paquets de ce type : $0$ à $9$, $10$ à $19$, …, $1990$ à $1999$. Il y a donc exactement $200 \times 2 = 400$ nombres de $0$ à $1999$ dont la somme des chiffres est divisible par $5$.

Il reste à retirer les nombres en trop, $0$, $1998$ et $1999$ :

- $0$ a pour somme des chiffres $0$, divisible par $5$ : il faut le retirer ;
- $1998$ a pour somme $27$ et $1999$ a pour somme $28$ : ils ne comptaient pas.

On obtient $400 - 1 = 399$.

**Réponse : $399$ nombres.**
