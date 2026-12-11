---
id: "41401"
title: "Cinq sapins, trois couleurs et cinq boules"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, principe-multiplicatif, permutations]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 104045 ; Кружок ВМШ 57 школы, 7 класс, 2005/06, занятие 13 «Свобода выбора», задача 1"
  url: "https://problems.ru/view_problem_details_new.php?id=104045"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/104045.html"
---

## Statement

Dima doit décorer cinq sapins placés en rang.

a) Il peint chaque sapin d'une seule couleur : argent, vert ou bleu. Il a autant de peinture qu'il veut. De combien de façons peut-il peindre les cinq sapins ?

b) Il a cinq boules de Noël : une rouge, une verte, une jaune, une bleue et une dorée. Il doit accrocher exactement une boule à chaque sapin. De combien de façons peut-il le faire ?

c) Et s'il a le droit d'accrocher plusieurs boules au même sapin (toutes les boules doivent être accrochées, et un sapin peut rester sans boule) ?

## Hints

1. Dans chaque question, demande-toi : qui choisit, et parmi quoi ? Les sapins choisissent une couleur ? Les boules choisissent un sapin ?
2. En a), chaque sapin a $3$ choix, indépendamment des autres. En b), le premier sapin a $5$ choix de boule, le deuxième n'en a plus que $4$…
3. En c), ce sont les boules qui choisissent : chaque boule a $5$ sapins possibles.

## Solution

**a)** Chaque sapin peut recevoir l'une des $3$ couleurs, quelle que soit la couleur des autres. Par la règle du produit, il y a
$$3 \times 3 \times 3 \times 3 \times 3 = 3^5 = 243$$
façons de peindre les sapins.

**b)** Le premier sapin peut recevoir n'importe laquelle des $5$ boules, le deuxième l'une des $4$ restantes, le troisième l'une des $3$ restantes, puis $2$, puis $1$. Cela donne
$$5 \times 4 \times 3 \times 2 \times 1 = 120$$
façons.

**c)** Cette fois, il vaut mieux raisonner du point de vue des boules : chacune des $5$ boules peut aller sur n'importe lequel des $5$ sapins, indépendamment des autres. Il y a donc
$$5 \times 5 \times 5 \times 5 \times 5 = 5^5 = 3125$$
façons.

**Réponses : a) $243$ ; b) $120$ ; c) $3125$.**

## Going further

En a) et en c), on compte des « fonctions » : chaque objet (sapin, puis boule) choisit librement une valeur, ce qui donne une puissance. En b), les choix s'épuisent, et l'on obtient une factorielle. Bien repérer « qui choisit quoi » évite de calculer $5^3$ au lieu de $3^5$.
