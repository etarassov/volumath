---
id: "41546"
title: "Deux équipes de hockey égales et le nombre d'égalités"
grade: 12
theme: probability-statistics
difficulty: 4
duration_min: 30
tags: [esperance, marche-aleatoire, probabilite, coefficients-binomiaux, variable-aleatoire]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65780 ; Заочная олимпиада по теории вероятностей и статистике, 2016, тур 1, задача 16. Le corrigé du site écrit 252/2048 pour le dernier terme, c'est 252/1024 ; le résultat final ≈ 1,707 est correct"
  url: "https://problems.ru/view_problem_details_new.php?id=65780"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65780.html"
---

## Statement

Deux équipes de hockey de même force décident de jouer jusqu'à ce que le total des buts marqués par les deux équipes atteigne $10$. Chaque but est marqué par l'une ou l'autre équipe avec la probabilité $\frac{1}{2}$, indépendamment des autres.

Quelle est l'espérance du nombre de moments où les deux équipes sont à égalité ? (On ne compte pas le début du match, à $0$-$0$.)

## Hints

1. Les égalités ne peuvent se produire qu'après un nombre pair de buts : après $2$, $4$, $6$, $8$ ou $10$ buts.
2. Pour chaque $k$, introduire une variable qui vaut $1$ s'il y a égalité après $2k$ buts, et $0$ sinon. Que vaut son espérance ?
3. Combien de suites de $2k$ buts donnent égalité ? C'est le nombre de façons de choisir quels buts sont marqués par la première équipe.

## Solution

**Le modèle.** Chaque but est marqué par l'équipe 1 ou l'équipe 2, avec la même probabilité. Après $2k$ buts, il y a égalité si chaque équipe en a marqué $k$.

**Indicateurs.** Pour $k = 1, \ldots, 5$, soit $I_k$ la variable aléatoire égale à $1$ s'il y a égalité après $2k$ buts, et $0$ sinon. Le nombre cherché est $X = I_1 + I_2 + \cdots + I_5$, et par linéarité de l'espérance, $E(X) = \sum E(I_k) = \sum P(I_k = 1)$.

**Probabilité d'égalité après $2k$ buts.** Il y a $2^{2k}$ suites de $2k$ buts, équiprobables, dont $\binom{2k}{k}$ ont exactement $k$ buts pour chaque équipe (on choisit les $k$ buts de l'équipe 1). Donc $P(I_k = 1) = \frac{\binom{2k}{k}}{4^k}$.

**Calcul.**
$$E(X) = \frac{2}{4} + \frac{6}{16} + \frac{20}{64} + \frac{70}{256} + \frac{252}{1024} = \frac{128 + 96 + 80 + 70 + 63}{256} = \frac{437}{256}.$$

**Réponse.** L'espérance est $\frac{437}{256} \approx \text{1,707}$.
