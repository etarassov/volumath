---
id: "41242"
title: "Trois chiffres pairs et trois chiffres impairs"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, combinaisons, principe-multiplicatif, chiffres, parite]
adapted_from: null
see_also: ["41234"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30704 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 18"
  url: "https://problems.ru/view_problem_details_new.php?id=30704"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30704.html"
---

## Statement

Combien existe-t-il de nombres à six chiffres dont l'écriture comporte exactement trois chiffres
pairs et trois chiffres impairs ? (Le chiffre $0$ est pair.)

## Hints

1. Commence par le premier chiffre : il ne peut pas valoir $0$. Combien de choix ? Que devient la répartition « pair / impair » une fois ce chiffre posé ?
2. Parmi les cinq autres places, combien doivent avoir la même parité que le premier chiffre ? De combien de façons peut-on choisir ces places ?
3. Combien de chiffres pairs y a-t-il ? Combien d'impairs ? Une fois la parité de chaque place décidée, combien de choix par place ?

## Solution

Il y a $5$ chiffres pairs ($0, 2, 4, 6, 8$) et $5$ chiffres impairs ($1, 3, 5, 7, 9$).

1. **Le premier chiffre.** Il est non nul : $9$ choix (les chiffres $1$ à $9$).
2. **Où mettre les chiffres de même parité que lui ?** Il faut trois chiffres de cette parité en tout, donc **deux** autres parmi les cinq places restantes. On choisit ces deux places parmi cinq : on les choisit l'une après l'autre ($5 \times 4$ façons), mais l'ordre ne compte pas, d'où
$$\frac{5 \times 4}{2} = 10 \text{ façons.}$$
3. **Les valeurs des chiffres.** Chacune des cinq places reçoit un chiffre d'une parité fixée par le choix de l'étape 2, et il y a toujours $5$ chiffres de chaque parité : $5$ choix par place, soit $5^5$ choix en tout.

Par le principe multiplicatif, le nombre de nombres est
$$9 \times 10 \times 5^5 = 90 \times 3125 = 281\,250 .$$

**Il y a $281\,250$ tels nombres.**

## Going further

Que devient la réponse si le $0$ était un chiffre impair ? Pourquoi, dans ce cas, le raisonnement est-il plus simple ?
