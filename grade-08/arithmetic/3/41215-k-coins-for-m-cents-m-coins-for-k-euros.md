---
id: "41215"
title: "k pièces pour m centimes, m pièces pour k euros"
grade: 8
theme: arithmetic
difficulty: 3
duration_min: 20
tags: [monnaie, somme, bijection, demonstration]
adapted_from: null
see_also: ["41255", "41254", "41256"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35037 ; источник на сайте не указан"
  url: "https://problems.ru/view_problem_details_new.php?id=35037"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35037.html"
---

## Statement

On utilise uniquement des pièces de $1$, $2$, $5$, $10$, $20$ et $50$ centimes et des pièces de
$1$ euro ($1$ euro vaut $100$ centimes).

On sait qu'avec $k$ de ces pièces on peut former exactement $m$ centimes. Montrer qu'avec $m$
pièces on peut former exactement $k$ euros.

## Hints

1. Range les valeurs par paires : $1$ et $100$, $2$ et $50$, $5$ et $20$, $10$ et $10$. Que vaut le produit des deux valeurs d'une paire ?
2. Remplace chaque pièce de valeur $v$ par $v$ pièces de la valeur « associée » $100 / v$. Combien de pièces obtiens-tu, et quelle somme ?

## Solution

Observons que pour chaque valeur $v$ (en centimes) il existe une valeur « associée » $100 / v$ :

$$1 \leftrightarrow 100, \qquad 2 \leftrightarrow 50, \qquad 5 \leftrightarrow 20, \qquad 10 \leftrightarrow 10 .$$

**La construction.** Partons des $k$ pièces qui font $m$ centimes. Remplaçons chaque pièce de
valeur $v$ par $v$ pièces de valeur $100 / v$.

- *Nombre de nouvelles pièces.* Une pièce de valeur $v$ est remplacée par $v$ pièces, autant que sa valeur en centimes. Le nombre total de nouvelles pièces est donc la somme des valeurs des anciennes pièces, c'est-à-dire $m$.
- *Valeur des nouvelles pièces.* Les $v$ nouvelles pièces valent ensemble $v \times \frac{100}{v} = 100$ centimes, soit $1$ euro. Chacune des $k$ anciennes pièces donne donc $1$ euro, et le total vaut $k$ euros.

**Exemple.** Avec $k = 3$ pièces, $50 + 5 + 1$, on forme $m = 56$ centimes. On remplace la
pièce de $50$ par $50$ pièces de $2$, celle de $5$ par $5$ pièces de $20$, celle de $1$ par une
pièce de $1$ euro : on a bien $50 + 5 + 1 = 56$ pièces, qui valent $1 + 1 + 1 = 3$ euros.

**Avec $m$ pièces on peut donc former $k$ euros.**

## Going further

Le résultat resterait-il vrai si l'on ajoutait la pièce de $2$ euros ? Chercher un contre-exemple.
