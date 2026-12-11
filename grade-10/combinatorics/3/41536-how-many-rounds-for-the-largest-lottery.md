---
id: "41536"
title: "Combien de tours pour la plus grosse loterie ?"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, combinaisons, permutations, maximum, echiquier, reformulation]
adapted_from: null
see_also: ["41503"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65291 ; Заочная олимпиада по теории вероятностей и статистике, 2009, задача 15"
  url: "https://problems.ru/view_problem_details_new.php?id=65291"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65291.html"
---

## Statement

Un championnat de dames se joue en plusieurs tours. Les villes et les jours des tours sont fixés par tirage au sort, avec les règles suivantes : deux tours ne peuvent pas avoir lieu dans la même ville, et deux tours ne peuvent pas avoir lieu le même jour. Une loterie est organisée : le gros lot revient à celui qui devine, avant le championnat, dans quelle ville et quel jour se jouera chacun des tours. Si personne ne devine, le gros lot revient au comité d'organisation.

Le pays compte $8$ villes, et $8$ jours sont prévus pour le championnat. Combien de tours le championnat doit-il compter pour que le comité ait la plus grande probabilité de garder le gros lot ?

## Hints

1. On cherche le nombre de tournois possibles pour un nombre $k$ de tours, et le $k$ qui rend ce nombre maximal. Pourquoi ?
2. Un calendrier à $k$ tours, c'est un choix de $k$ villes, de $k$ jours et une façon d'associer chaque ville choisie à un jour choisi. Penser à $k$ tours sur un échiquier $8 \times 8$ sans qu'elles se menacent.
3. Calculer le rapport entre le nombre de calendriers à $k + 1$ tours et à $k$ tours.

## Solution

**Le problème revient à compter.** Si tous les calendriers à $k$ tours sont équiprobables, la probabilité que quelqu'un devine est $\frac{1}{N_k}$, où $N_k$ est le nombre de calendriers possibles à $k$ tours. Le comité garde le gros lot avec la plus grande probabilité quand $N_k$ est le plus grand possible.

**Compter $N_k$.** Un calendrier à $k$ tours est un placement de $k$ « cases » dans un tableau $8 \times 8$ (villes en lignes, jours en colonnes), avec au plus une case par ligne et par colonne. On choisit $k$ villes parmi $8$ : $\binom{8}{k}$ façons ; $k$ jours parmi $8$ : $\binom{8}{k}$ façons ; puis on associe aux $k$ villes choisies les $k$ jours choisis, dans un ordre quelconque : $k!$ façons. Donc
$$N_k = \binom{8}{k}^2 \times k!.$$

**Valeurs.** 

| $k$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
|---|---|---|---|---|---|---|---|---|---|
| $N_k$ | $1$ | $64$ | $1568$ | $18\,816$ | $117\,600$ | $376\,320$ | $564\,480$ | $322\,560$ | $40\,320$ |

**Pourquoi $k = 6$ ?** En utilisant $\binom{8}{k} = \frac{8!}{k!\,(8-k)!}$, on trouve $N_k = \frac{(8!)^2}{k!\,((8-k)!)^2}$, d'où
$$\frac{N_{k+1}}{N_k} = \frac{(8-k)^2}{k+1}.$$
Ce rapport est supérieur à $1$ tant que $(8 - k)^2 > k + 1$ : c'est le cas pour $k \leqslant 5$ ($9 > 6$ pour $k = 5$), et ce n'est plus le cas à partir de $k = 6$ ($4 < 7$). La suite $N_k$ croît jusqu'à $N_6$ puis décroît.

**Conclusion.** Il faut **$6$ tours**.
