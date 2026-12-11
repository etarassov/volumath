---
id: "41542"
title: "Un numéro que personne d'autre n'a obtenu"
grade: 12
theme: probability-statistics
difficulty: 4
duration_min: 35
tags: [probabilite, inclusion-exclusion, denombrement, des, independance]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65337 ; Заочная олимпиада по теории вероятностей и статистике, 2012, задача 13"
  url: "https://problems.ru/view_problem_details_new.php?id=65337"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65337.html"
---

## Statement

Pierre et $9$ autres personnes jouent à ce jeu : chacun lance un dé (équilibré, à six faces). Un joueur gagne un prix s'il obtient un numéro qu'aucun autre joueur n'a obtenu.

a) Quelle est la probabilité que Pierre gagne un prix ?

b) Quelle est la probabilité que quelqu'un au moins gagne un prix ?

## Hints

1. a) Faire lancer le dé à Pierre d'abord. Quelle est la probabilité que chacun des neuf autres joueurs obtienne un numéro différent du sien ?
2. b) Passer à l'événement contraire : personne ne gagne, c'est-à-dire aucun numéro n'est obtenu par exactement un joueur.
3. b) Pour compter ces situations, utiliser l'inclusion-exclusion sur l'ensemble $J$ des numéros obtenus exactement une fois.

## Solution

**a)** Les lancers sont indépendants. Quel que soit le numéro obtenu par Pierre, chacun des neuf autres joueurs obtient un numéro différent avec la probabilité $\frac{5}{6}$. La probabilité que Pierre gagne est donc
$$\left(\frac{5}{6}\right)^9 \approx \text{0,194}.$$

**b)** Passons à l'événement contraire : *personne* ne gagne, c'est-à-dire qu'aucun des six numéros n'est obtenu exactement une fois. Il y a $6^{10}$ résultats équiprobables. Comptons ceux où aucun numéro n'apparaît exactement une fois.

Pour un ensemble $J$ de $j$ numéros, notons $E_J$ l'ensemble des résultats où chaque numéro de $J$ apparaît exactement une fois (les autres numéros étant libres). Pour construire un tel résultat : on choisit, dans l'ordre, un joueur pour chaque numéro de $J$, soit $10 \times 9 \times \cdots \times (10 - j + 1)$ façons, puis chacun des $10 - j$ joueurs restants choisit l'un des $6 - j$ autres numéros : $(6 - j)^{10 - j}$ façons. Notons $P_j = 10 \times 9 \times \cdots \times (11 - j)$ (avec $P_0 = 1$). Il y a $\binom{6}{j}$ ensembles $J$ de taille $j$.

Par inclusion-exclusion, le nombre de résultats où aucun numéro n'apparaît exactement une fois est
$$\sum_{j=0}^{6} (-1)^j \binom{6}{j} P_j (6 - j)^{10 - j}.$$
Le calcul donne $4\,916\,436$, d'où une probabilité de « personne ne gagne » égale à $\frac{4\,916\,436}{6^{10}} = \frac{4\,916\,436}{60\,466\,176} \approx \text{0,081}$.

**Réponse b)** La probabilité que quelqu'un au moins gagne un prix est $1 - \text{0,081} \approx \text{0,919}$.
