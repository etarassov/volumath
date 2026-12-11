---
id: "41541"
title: "Six victoires pour gagner la partie"
grade: 11
theme: probability-statistics
difficulty: 3
duration_min: 20
tags: [probabilite, denombrement, loi-binomiale, strategie, evenement-contraire]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65319 ; Заочная олимпиада по теории вероятностей и статистике, 2011, задача 11"
  url: "https://problems.ru/view_problem_details_new.php?id=65319"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65319.html"
---

## Statement

Les Experts et les Téléspectateurs jouent à un jeu télévisé en manches : le premier à gagner six manches a gagné la partie. À chaque manche, les Experts gagnent avec la probabilité $\text{0,6}$ ; il n'y a pas de match nul, et les manches sont indépendantes.

À présent, les Experts sont menés : $3$ manches contre $4$. Quelle est la probabilité qu'ils gagnent quand même la partie ?

## Hints

1. De combien de manches les Experts ont-ils encore besoin ? Et les Téléspectateurs ?
2. Combien de manches faudra-t-il jouer, au plus ? Imaginer qu'on joue toujours ce nombre de manches, même si la partie est décidée avant.
3. Les Experts gagnent la partie si et seulement si, sur ces manches, ils en gagnent au moins un certain nombre.

## Solution

**Ce qui reste à jouer.** Les Experts ont $3$ victoires et ont besoin de $6$ : il leur manque $3$ victoires. Les Téléspectateurs en ont $4$ : il leur manque $2$ victoires. La partie se termine au plus tard après $3 + 2 - 1 = 4$ manches supplémentaires (au bout de $4$ manches, l'un des deux camps a forcément atteint son objectif).

**Une astuce.** Imaginons qu'on joue toujours $4$ manches de plus, même si la partie est déjà décidée. Les Experts gagnent la partie si et seulement s'ils gagnent **au moins $3$** de ces $4$ manches (alors les Téléspectateurs en gagnent au plus $1$, et n'atteignent pas $2$).

**Calcul.**

- Exactement $3$ manches gagnées sur $4$ : $\binom{4}{3} \times \text{0,6}^3 \times \text{0,4} = 4 \times \text{0,216} \times \text{0,4} = \text{0,3456}$.
- Les $4$ manches gagnées : $\text{0,6}^4 = \text{0,1296}$.

La probabilité cherchée est $\text{0,3456} + \text{0,1296} = \text{0,4752}$.

**Vérification par l'autre méthode.** Les Experts gagnent soit en gagnant les $3$ manches suivantes ($\text{0,6}^3 = \text{0,216}$), soit en perdant exactement une des trois manches suivantes puis en gagnant la quatrième : $3 \times \text{0,6}^2 \times \text{0,4} \times \text{0,6} = \text{0,2592}$. Total : $\text{0,216} + \text{0,2592} = \text{0,4752}$. On retrouve le même résultat.

**Réponse : $\text{0,4752}$.**
