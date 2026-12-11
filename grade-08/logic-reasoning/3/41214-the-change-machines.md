---
id: "41214"
title: "Les distributeurs de monnaie"
grade: 8
theme: logic-reasoning
difficulty: 3
duration_min: 25
tags: [monnaie, unicite, raisonnement-par-l-absurde, echanges]
adapted_from: null
see_also: ["41256"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32033 ; Турнир им. Ломоносова, 1983, задача 6"
  url: "https://problems.ru/view_problem_details_new.php?id=32033"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/32033.html"
---

## Statement

Au pays de Numérie, il existe des pièces de $1$, $2$, $3$, $5$, $10$, $15$ et $20$ centimes. Les
pièces de $10$, $15$ et $20$ centimes sont blanches, les autres sont jaunes.

À la gare, des distributeurs échangent :

- une pièce de $20$ contre $15 + 2 + 2 + 1$ ;
- une pièce de $15$ contre $10 + 2 + 2 + 1$ ;
- une pièce de $10$ contre $3 + 3 + 2 + 2$.

Pierre avait uniquement des pièces blanches, pour un total de $125$ centimes. Il les a échangées,
encore et encore, jusqu'à n'avoir plus que des pièces jaunes. Victor regarde le résultat et
déclare : « Je sais exactement quelles pièces tu avais au départ. »

Quelles pièces Pierre avait-il ?

## Hints

1. Compare ce que donnent deux pièces de $15$ et ce que donnent une pièce de $10$ et une pièce de $20$, une fois tout changé en pièces jaunes.
2. Si Pierre avait deux pièces de $15$, ou à la fois une pièce de $10$ et une de $20$, Victor pourrait-il conclure ?
3. $125$ est impair : combien de pièces de $15$ faut-il au moins ?

## Solution

**Ce que devient chaque pièce blanche.** On échange jusqu'au bout :

- $10 \to 3 + 3 + 2 + 2$ ;
- $15 \to 10 + 2 + 2 + 1 \to (3 + 3 + 2 + 2) + 2 + 2 + 1$ ;
- $20 \to 15 + 2 + 2 + 1 \to (3 + 3 + 2 + 2 + 2 + 2 + 1) + 2 + 2 + 1$.

Donc deux pièces de $15$ donnent au total deux $1$, huit $2$ et quatre $3$. Une pièce de $10$ et
une pièce de $20$ donnent aussi deux $1$, huit $2$ et quatre $3$ : exactement le même résultat.

**Ce que Victor peut savoir.** Si Pierre avait eu au moins deux pièces de $15$, on pourrait les
remplacer par une pièce de $10$ et une de $20$ sans changer le résultat, et Victor ne pourrait
pas trancher. De même, s'il avait eu à la fois une pièce de $10$ et une de $20$. Donc Pierre
avait au plus une pièce de $15$, et il n'avait pas à la fois des pièces de $10$ et de $20$.

**La somme.** $125$ est impair, alors que $10$ et $20$ sont pairs : il y avait un nombre impair
de pièces de $15$, donc exactement une. Les autres pièces font $110$ centimes, et ce sont soit
uniquement des pièces de $10$, soit uniquement des pièces de $20$. Or $110$ n'est pas un multiple
de $20$ : ce sont onze pièces de $10$.

**Vérification.** Avec une pièce de $15$ et onze pièces de $10$, Pierre obtient une seule pièce
de $1$. Inversement, chaque pièce de $20$ produit deux pièces de $1$ et chaque pièce de $15$ en
produit une : n'avoir qu'une pièce de $1$ impose aucune pièce de $20$ et une seule pièce de $15$.
Les $110$ centimes restants sont alors forcément onze pièces de $10$. Victor avait donc bien les
moyens de conclure.

**Pierre avait une pièce de $15$ centimes et onze pièces de $10$ centimes.**
