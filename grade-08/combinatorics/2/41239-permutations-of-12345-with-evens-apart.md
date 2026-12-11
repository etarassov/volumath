---
id: "41239"
title: "Les nombres écrits avec 1, 2, 3, 4, 5 où les chiffres pairs sont séparés"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, permutations, complementaire, chiffres]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35748 ; источник на сайте не указан"
  url: "https://problems.ru/view_problem_details_new.php?id=35748"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35748.html"
---

## Statement

On écrit les cinq chiffres $1, 2, 3, 4, 5$ dans un ordre quelconque, chacun une seule fois, pour former
un nombre de cinq chiffres. Combien de ces nombres ont leurs deux chiffres pairs, $2$ et $4$, **non
voisins** ?

## Hints

1. Combien de nombres peut-on former en tout avec ces cinq chiffres ?
2. Il est plus facile de compter les nombres où le $2$ et le $4$ sont voisins, puis de les retirer du total.
3. Pour que $2$ et $4$ soient voisins, ils occupent deux places consécutives : combien de paires de places consécutives y a-t-il sur cinq places ? Dans quel ordre mettre $2$ et $4$ ?

## Solution

**Tous les nombres.** Les cinq chiffres s'écrivent dans un ordre quelconque : $5! = 120$ nombres.

**Ceux où $2$ et $4$ sont voisins.** Deux places consécutives parmi cinq : $(1, 2)$, $(2, 3)$,
$(3, 4)$, $(4, 5)$, soit $4$ possibilités. Sur ces deux places, on met $2$ et $4$ dans l'un des
deux ordres : $2$ façons. Les trois chiffres impairs se rangent sur les trois places restantes de
$3! = 6$ façons. Cela fait $4 \times 2 \times 6 = 48$ nombres.

**Conclusion.** Les nombres voulus sont les autres : $120 - 48 = 72$.

*Autre méthode.* On range d'abord les trois chiffres impairs : $3! = 6$ façons. Cela crée
$4$ « espaces » (avant, entre, après) : $\_\ 1\ \_\ 3\ \_\ 5\ \_$. Pour que les chiffres pairs ne
soient pas voisins, il faut les mettre dans deux espaces différents : $4$ choix pour le $2$, puis
$3$ pour le $4$. Donc $6 \times 4 \times 3 = 72$.

**Il y a $72$ tels nombres.**
