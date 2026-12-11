---
id: "41238"
title: "Dix chiffres, deux au moins égaux"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [denombrement, complementaire, principe-multiplicatif, factorielle, chiffres]
adapted_from: null
see_also: ["41237", "41305"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60343 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 3 «Комбинаторика-1», задача 44"
  url: "https://problems.ru/view_problem_details_new.php?id=60343"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60343.html"
---

## Statement

Combien existe-t-il de nombres de dix chiffres dans l'écriture desquels **deux chiffres au moins sont
égaux** ?

## Hints

1. Combien y a-t-il de nombres à dix chiffres en tout ? Le premier chiffre ne peut pas être $0$.
2. Quel est le contraire de « deux chiffres au moins sont égaux » ?
3. Compte les nombres à dix chiffres **tous différents** : $9$ choix pour le premier, puis $9$ pour le deuxième (le $0$ est maintenant permis, mais pas le chiffre déjà utilisé), puis $8$…

## Solution

Il y a $9 \times 10^9$ nombres à dix chiffres : $9$ choix pour le premier chiffre, $10$ pour chacun
des neuf autres.

Comptons ceux dont **tous les chiffres sont différents**. Comme il n'y a que dix chiffres
disponibles, un tel nombre les utilise tous exactement une fois.

- Premier chiffre : $9$ choix (tout sauf $0$).
- Deuxième chiffre : il peut être $0$, mais pas le chiffre déjà utilisé : $9$ choix.
- Troisième chiffre : $8$ choix, puis $7$, puis $6$, …, et enfin $1$ choix pour le dixième.

Cela fait $9 \times 9 \times 8 \times 7 \times \cdots \times 1 = 9 \times 9!$ nombres, soit
$9 \times 362\,880 = 3\,265\,920$.

Les autres nombres à dix chiffres ont au moins deux chiffres égaux :
$$9 \times 10^9 - 9 \times 9! = 9\,000\,000\,000 - 3\,265\,920 = 8\,996\,734\,080 .$$

**Il y a $9 \times 10^9 - 9 \times 9! = 8\,996\,734\,080$ nombres de dix chiffres où deux chiffres au
moins sont égaux.**

## Going further

Combien y a-t-il de nombres de onze chiffres dont deux chiffres au moins sont égaux ? Que
remarque-t-on ?
