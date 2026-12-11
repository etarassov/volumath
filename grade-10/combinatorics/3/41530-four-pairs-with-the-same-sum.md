---
id: "41530"
title: "Quatre paires de même somme"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [principe-des-tiroirs, paires, somme, denombrement, majoration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 110061 ; Всероссийская олимпиада по математике, 2001, 4-й вариант, 11 класс, задача 01.4.11.8 (авторы Храмцов Д., Челноков Г.Р.). La solution du site écrit « 106·105 : 2 = 5460 » ; c'est 105·104 : 2 = 5460, le raisonnement est refait ici avec $105$ nombres"
  url: "https://problems.ru/view_problem_details_new.php?id=110061"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/110061.html"
---

## Statement

Montrer que, dans tout ensemble de $117$ nombres de trois chiffres deux à deux différents, on peut choisir quatre sous-ensembles deux à deux disjoints dont les sommes des éléments sont égales.

## Hints

1. Quatre sous-ensembles à deux éléments, ce serait déjà très bien. Combien de paires d'éléments a-t-on ? Quelles sommes sont possibles ?
2. Si chaque somme apparaissait au plus trois fois, combien de paires pourrait-on avoir au maximum ?
3. Deux paires de même somme peuvent-elles avoir un élément en commun ?

## Solution

On montre même qu'il suffit d'en prendre $105$ parmi les $117$ nombres, et de chercher quatre **paires** de même somme.

**Le nombre de paires.** Avec $105$ nombres, on a $\frac{105 \times 104}{2} = 5460$ paires.

**Les sommes possibles.** Deux nombres différents de trois chiffres ont une somme comprise entre $100 + 101 = 201$ et $998 + 999 = 1997$ : cela fait $1997 - 201 + 1 = 1797$ valeurs possibles, au plus $1800$.

**Tiroirs.** Si chaque valeur de somme était obtenue par au plus trois paires, on aurait au plus $3 \times 1800 = 5400$ paires. Or $5460 > 5400$. Il existe donc une somme obtenue par au moins quatre paires.

**Les paires sont disjointes.** Deux paires différentes de même somme n'ont aucun élément en commun : si $x + y = x + z$, alors $y = z$ et les paires seraient égales.

**Conclusion.** On obtient quatre paires deux à deux disjointes, de même somme.
