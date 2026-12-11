---
id: "41420"
title: "Des cartes de toutes les couleurs"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, combinaisons, cartes, disjonction-de-cas]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30343 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 3 «Комбинаторика-1», задача 34"
  url: "https://problems.ru/view_problem_details_new.php?id=30343"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30343.html"
---

## Statement

Un jeu de $52$ cartes comporte $4$ couleurs (pique, cœur, carreau, trèfle) et, dans chaque couleur, $13$ valeurs (as, $2$, $3$, …, $10$, valet, dame, roi).

De combien de façons peut-on choisir dans ce jeu, sans tenir compte de l'ordre :

a) $4$ cartes de couleurs toutes différentes et de valeurs toutes différentes ?

b) $6$ cartes parmi lesquelles les $4$ couleurs sont représentées ?

## Hints

1. En a), il y a exactement une carte de chaque couleur. Choisis la carte de pique, puis celle de cœur…
2. En b), comment $6$ cartes peuvent-elles se répartir entre $4$ couleurs, chacune présente au moins une fois ? Écris $6$ comme somme de quatre entiers au moins égaux à $1$.
3. $6 = 3 + 1 + 1 + 1$ ou $6 = 2 + 2 + 1 + 1$. Traite les deux cas séparément.

## Solution

**a)** Il y a exactement une carte de chaque couleur. La carte de pique peut avoir n'importe laquelle des $13$ valeurs ; celle de cœur l'une des $12$ autres valeurs ; celle de carreau l'une des $11$ restantes ; celle de trèfle l'une des $10$ restantes. Comme les couleurs distinguent les cartes, on ne compte rien deux fois :
$$13 \times 12 \times 11 \times 10 = 17\,160.$$

**b)** Les $4$ couleurs sont présentes parmi $6$ cartes. En notant combien de cartes il y a de chaque couleur, on obtient quatre nombres au moins égaux à $1$ et de somme $6$ : soit une couleur a $3$ cartes et les autres $1$, soit deux couleurs ont $2$ cartes et les deux autres $1$.

Rappel : on choisit $2$ cartes parmi $13$ de $\frac{13 \times 12}{2} = 78$ façons, et $3$ cartes parmi $13$ de $\frac{13 \times 12 \times 11}{6} = 286$ façons.

*Cas $3 + 1 + 1 + 1$.* On choisit la couleur qui a $3$ cartes ($4$ façons), ses $3$ cartes ($286$ façons), puis une carte dans chacune des trois autres couleurs ($13 \times 13 \times 13 = 2197$ façons) :
$$4 \times 286 \times 2197 = 2\,513\,368.$$

*Cas $2 + 2 + 1 + 1$.* On choisit les deux couleurs qui ont $2$ cartes : $\frac{4 \times 3}{2} = 6$ façons. Puis $2$ cartes dans chacune ($78 \times 78$ façons) et $1$ carte dans chacune des deux autres ($13 \times 13$ façons) :
$$6 \times 78^2 \times 13^2 = 6 \times 6084 \times 169 = 6\,169\,176.$$

Les deux cas ne se recouvrent pas. Au total :
$$2\,513\,368 + 6\,169\,176 = 8\,682\,544.$$

**Réponses : a) $17\,160$ façons ; b) $8\,682\,544$ façons.**

## Going further

Un piège classique en b) : choisir d'abord une carte de chaque couleur ($13^4$ façons), puis $2$ cartes quelconques parmi les $48$ restantes. Ce comptage compte certaines mains plusieurs fois (laquelle des deux piques était « la » pique obligatoire ?) et donne un résultat trop grand.
