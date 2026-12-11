---
id: "41317"
title: "Le Père Noël et ses 3 630 façons de remplir le traîneau"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [denombrement, principe-multiplicatif, divisibilite, encadrement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65126 ; Всероссийская олимпиада по математике, 2014/2015, региональный этап, 11 класс, задача 11.2 (автор Волченков С.Г.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65126"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65126.html"
---

## Statement

Plusieurs couples mariés sont venus à la fête du Nouvel An, chacun avec ses enfants : chaque
couple a entre $1$ et $10$ enfants. Le Père Noël choisit un enfant, une maman et un papa, issus
de **trois familles différentes**, et les promène dans son traîneau.

Il s'avère qu'il y a exactement $3\,630$ façons de choisir un tel trio. Combien y avait-il
d'enfants à la fête ?

## Hints

1. Appelle $p$ le nombre de couples et $d$ le nombre d'enfants. Combien de trios contiennent un
   enfant donné ?
2. Tu dois trouver $d(p-1)(p-2) = 3\,630$. Que dit la condition « entre $1$ et $10$ enfants par
   couple » sur $d$ par rapport à $p$ ?
3. Décompose $3\,630$ en facteurs premiers et cherche deux diviseurs consécutifs $p - 2$ et
   $p - 1$.

## Solution

Soit $p$ le nombre de couples et $d$ le nombre d'enfants.

**Le nombre de trios.** Fixons un enfant. La maman doit venir d'une des $p - 1$ autres familles,
et le papa d'une des $p - 2$ familles restantes (ni celle de l'enfant, ni celle de la maman).
Chaque enfant fait donc partie de $(p-1)(p-2)$ trios, et

$$d\,(p-1)(p-2) = 3\,630.$$

**Une borne sur $p$.** Chaque couple a au plus $10$ enfants, donc $d \le 10p$. Alors

$$3\,630 = d\,(p-1)(p-2) \le 10p \cdot p \cdot p = 10p^3,$$

d'où $p^3 \ge 363 > 343 = 7^3$, et $p \ge 8$. En particulier $p - 2 \ge 6$.

**Les diviseurs.** On a $3\,630 = 2 \times 3 \times 5 \times 11^2$, et $p - 2$ et $p - 1$ sont
deux diviseurs consécutifs de $3\,630$. Deux entiers consécutifs n'ont pas de diviseur commun
autre que $1$, donc $11$ divise au plus l'un des deux.

- Si aucun des deux n'est multiple de $11$, ils divisent tous les deux $2 \times 3 \times 5 = 30$,
  et leur produit aussi (ils sont premiers entre eux). Or $(p-2)(p-1) \ge 6 \times 7 = 42 > 30$ :
  impossible.
- Si l'un des deux est multiple de $11$, l'autre n'est pas multiple de $11$, donc il divise $30$,
  et il vaut au moins $6$ : c'est $6$, $10$, $15$ ou $30$. Il est voisin d'un multiple de $11$,
  c'est-à-dire de $5$, $7$, $9$, $11$, $14$, $16$, $29$ ou $31$ : seul $10$, voisin de $11$,
  convient. Les deux nombres sont donc $10$ et $11$, et comme ils sont consécutifs,
  $p - 2 = 10$ et $p - 1 = 11$.

Donc $p = 12$ et $d = 3\,630 / (10 \times 11) = 33$. On vérifie que c'est possible : $33$ enfants
pour $12$ couples, par exemple $9$ couples avec $3$ enfants et $3$ couples avec $2$ enfants, et
chaque couple a bien entre $1$ et $10$ enfants.

**Il y avait $33$ enfants à la fête.**
