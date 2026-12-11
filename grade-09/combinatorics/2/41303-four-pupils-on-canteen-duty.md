---
id: "41303"
title: "Quatre élèves de service à la cantine"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, combinaisons, principe-multiplicatif]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60379 ; Алфутова Н.Б., Устинов А.В. «Алгебра и теория чисел», МЦНМО, 2002, задача 02.045"
  url: "https://problems.ru/view_problem_details_new.php?id=60379"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60379.html"
---

## Statement

Dans une classe de $28$ élèves, on désigne $4$ élèves pour aider au service de la cantine. Les
quatre élèves ont tous le même rôle.

a) De combien de façons peut-on choisir l'équipe de service ?

b) Combien de ces équipes contiennent Kylian, un élève de la classe ?

## Hints

1. Commence par compter les façons de choisir un premier élève, puis un deuxième, un troisième
   et un quatrième, comme si l'ordre comptait.
2. Une même équipe de quatre a été comptée plusieurs fois dans ce calcul. Combien de fois ?
3. Pour b), si Kylian fait partie de l'équipe, il ne reste qu'à choisir ses trois coéquipiers.

## Solution

**a)** Choisissons les élèves un par un. Le premier peut être n'importe lequel des $28$, le
deuxième l'un des $27$ restants, le troisième l'un des $26$, le quatrième l'un des $25$. Cela fait

$$28 \times 27 \times 26 \times 25 = 491\,400$$

choix **ordonnés**.

Mais l'ordre ne compte pas : une même équipe $\{A, B, C, D\}$ apparaît dans cette liste autant de
fois qu'il y a de façons de ranger ses quatre membres, c'est-à-dire
$4 \times 3 \times 2 \times 1 = 24$ fois. Le nombre d'équipes est donc

$$\frac{28 \times 27 \times 26 \times 25}{24} = 20\,475.$$

**b)** Kylian est dans l'équipe : il reste à choisir $3$ élèves parmi les $27$ autres. Le même
raisonnement donne $27 \times 26 \times 25$ choix ordonnés, et chaque trio est compté
$3 \times 2 \times 1 = 6$ fois :

$$\frac{27 \times 26 \times 25}{6} = 2\,925.$$

**Il y a $20\,475$ équipes possibles, dont $2\,925$ contiennent Kylian.**

## Going further

Le nombre de façons de choisir $k$ objets parmi $n$ se note $\binom{n}{k}$ (« $k$ parmi $n$ »).
On vient de calculer $\binom{28}{4} = 20\,475$ et $\binom{27}{3} = 2\,925$. On peut remarquer que
$2\,925 / 20\,475 = 1/7 = 4/28$ : c'est logique, puisque chaque élève fait partie de la même
proportion d'équipes et qu'une équipe contient $4$ élèves sur $28$.
