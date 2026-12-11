---
id: "41651"
title: "1986 nombres, 1985 diviseurs premiers, et un carré parfait"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [principe-des-tiroirs, tiroirs, sous-ensembles, parite, nombres-premiers, carres-parfaits]
adapted_from: null
see_also: ["41650"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79488 ; Московская математическая олимпиада, 49-я, 1986, 7 класс, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=79488"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/79488.html"
---

## Statement

Le produit de $1\,986$ entiers naturels a exactement $1\,985$ diviseurs premiers différents.

Montrer que l'un de ces nombres, ou le produit de plusieurs d'entre eux, est le carré d'un entier naturel.

## Hints

1. Quand un produit est-il un carré parfait ? Regardez les exposants des nombres premiers.
2. Pour chaque sous-ensemble des $1\,986$ nombres, regardez uniquement la **parité** des exposants des $1\,985$ nombres premiers dans son produit.
3. Combien de sous-ensembles ? Combien de « profils de parité » possibles ?
4. Si deux sous-ensembles ont le même profil, que dire de leur différence symétrique ?

## Solution

Un entier est un carré parfait si et seulement si, dans sa décomposition en facteurs premiers, tous les exposants sont pairs.

Notons $p_1, \ldots, p_{1985}$ les nombres premiers qui divisent le produit. À un sous-ensemble $S$ des $1\,986$ nombres, associons le **profil de parité** de son produit $P(S)$ : la liste de $1\,985$ chiffres $0$ ou $1$, le $k$-ième étant la parité de l'exposant de $p_k$ dans $P(S)$. Il y a $2^{1985}$ profils possibles.

Or il y a $2^{1986}$ sous-ensembles (chaque nombre est pris ou non), soit strictement plus que de profils. D'après le principe des tiroirs, deux sous-ensembles différents $S$ et $T$ ont le même profil.

Retirons de $S$ et $T$ leurs éléments communs : on obtient $S'$ et $T'$, disjoints, qui ne sont pas tous les deux vides, et dont les produits $P(S')$ et $P(T')$ ont encore le même profil (on a divisé chaque produit par le même nombre). Pour chaque nombre premier $p_k$, les exposants de $p_k$ dans $P(S')$ et $P(T')$ ont donc la même parité, et leur somme est paire. Or le produit $P(S') \times P(T')$ est le produit des nombres de $S' \cup T'$, un ensemble non vide : **tous ses exposants sont pairs, c'est un carré parfait.**

Ainsi, le produit de certains des $1\,986$ nombres (au moins un) est un carré. $\square$
