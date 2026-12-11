---
id: "41408"
title: "2010 et 2011 peuvent-ils être voisins ?"
grade: 8
theme: logic-reasoning
difficulty: 3
duration_min: 15
tags: [chiffres, ordre, raisonnement-par-l-absurde]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65096 ; Олимпиада имени Леонарда Эйлера (для 8 классов), 2011, 3 тур, задача 5 (автор С.Г. Волченков)"
  url: "https://problems.ru/view_problem_details_new.php?id=65096"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65096.html"
---

## Statement

On prend $100$ nombres entiers consécutifs. On les range d'abord par somme des chiffres croissante, et, quand deux nombres ont la même somme des chiffres, du plus petit au plus grand.

Les nombres $2010$ et $2011$ peuvent-ils se retrouver côte à côte dans ce rangement ?

## Hints

1. La somme des chiffres de $2010$ vaut $3$, celle de $2011$ vaut $4$. Si $2010$ est juste avant $2011$, que peut-on dire de $2010$ parmi les nombres de somme $3$ ?
2. Et de $2011$ parmi les nombres de somme $4$ ?
3. Pense à $2002$ et à $2100$.

## Solution

Supposons que $2010$ et $2011$ soient voisins. Comme $2010$ a pour somme des chiffres $3$ et $2011$ a pour somme $4$, et que le rangement suit les sommes croissantes, $2010$ est juste avant $2011$. Alors :

- $2010$ est le **dernier** des nombres de somme $3$, donc le plus grand nombre de somme $3$ de la liste ;
- $2011$ est le **premier** des nombres de somme $4$, donc le plus petit nombre de somme $4$ de la liste.

Regardons $2100$, de somme $3$ et plus grand que $2010$ : il ne peut pas être dans la liste. Regardons $2002$, de somme $4$ et plus petit que $2011$ : il ne peut pas non plus être dans la liste.

Mais la liste contient $2010$ et $2011$, et elle est formée de $100$ entiers **consécutifs**. Si $2002$ n'y est pas, elle commence après $2002$, donc au plus tôt à $2003$, et se termine au plus tôt à $2102$. Alors elle contient tous les entiers de $2011$ à $2102$, en particulier $2100$. Contradiction.

**Non, $2010$ et $2011$ ne peuvent pas être voisins.**
