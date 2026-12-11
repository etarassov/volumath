---
id: "41617"
title: "Quatre poids et une balance"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, principe-multiplicatif, balance, majoration, construction]
adapted_from: null
see_also: ["0182", "3606"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60897 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 5, § 3, задача 05.059. La question russe « combien de masses peut-on peser » sous-entend « au plus » : la réponse dépend des poids choisis"
  url: "https://problems.ru/view_problem_details_new.php?id=60897"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60897.html"
---

## Statement

On dispose d'une balance à deux plateaux, sans aiguille ni graduation, et de quatre poids dont
on choisit les masses. On pose l'objet à peser sur un plateau, et des poids sur la balance de
façon qu'elle soit en équilibre : on connaît alors exactement la masse de l'objet.

1. Si les poids ne peuvent être posés que sur le plateau qui ne porte pas l'objet, combien de
   masses différentes peut-on peser au maximum avec ces quatre poids ?
2. Même question si l'on a le droit de poser des poids sur les deux plateaux.

Dans chaque cas, il faut montrer qu'on ne peut pas faire mieux, et proposer quatre poids qui
atteignent ce maximum.

## Hints

1. Dans la première situation, chaque poids a deux possibilités : sur le plateau, ou pas.
2. Dans la deuxième situation, chaque poids a trois possibilités. Que se passe-t-il quand on
   échange tous les poids d'un plateau avec ceux de l'autre ?
3. Pour atteindre le maximum, essaie des poids de $1$, $2$, $4$, $8$ dans la première
   situation, et de $1$, $3$, $9$, $27$ dans la seconde.

## Solution

**1. Les poids sur un seul plateau.** Chaque poids est sur le plateau ou n'y est pas : il y a
$2^4 = 16$ façons de choisir les poids posés. L'une d'elles consiste à n'en poser aucun, ce
qui ne pèse rien. Il reste $15$ choix, qui donnent **au plus $15$** masses différentes.

Avec des poids de $1$, $2$, $4$ et $8$ grammes, on obtient toutes les masses entières de $1$ à
$15$ grammes. En effet, tout entier de $1$ à $15$ est une somme de certains de ces nombres
(c'est son écriture en base deux) : par exemple $11 = 8 + 2 + 1$ et $6 = 4 + 2$.

**Avec un seul plateau, on peut peser au plus $15$ masses, et c'est atteint.**

**2. Les poids sur les deux plateaux.** Chaque poids a maintenant trois possibilités : sur le
plateau de l'objet, sur l'autre plateau, ou pas utilisé. Il y a $3^4 = 81$ dispositions. La
masse mesurée vaut

$$(\text{poids sur l'autre plateau}) - (\text{poids à côté de l'objet}).$$

- La disposition où aucun poids n'est utilisé ne mesure rien.
- Les $80$ autres dispositions vont par paires : échanger les poids des deux plateaux change la
  masse mesurée en son opposé. Dans chaque paire, au plus une des deux dispositions donne une
  masse positive.

Il y a $40$ paires, donc **au plus $40$** masses différentes.

Avec des poids de $1$, $3$, $9$ et $27$ grammes, on pèse toutes les masses entières de $1$ à
$40$ grammes. Avec $1$ et $3$, on pèse de $1$ à $4$ : $1$, $2 = 3 - 1$, $3$, $4 = 3 + 1$. En
ajoutant $9$, on pèse de $5$ à $13$ en écrivant $9 - 4, \ldots, 9 - 1, 9, 9 + 1, \ldots, 9 + 4$.
En ajoutant $27$, on pèse de $14$ à $40$ en écrivant $27 - 13, \ldots, 27, \ldots, 27 + 13$.

**Avec les deux plateaux, on peut peser au plus $40$ masses, et c'est atteint.**

## Going further

Avec $n$ poids, les mêmes arguments donnent au plus $2^n - 1$ masses sur un plateau et au plus
$\frac{3^n - 1}{2}$ sur deux plateaux, atteints par les puissances de $2$ et les puissances de
$3$.
