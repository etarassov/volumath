---
id: "41639"
title: "Les entiers jusqu'à 16 500 qui ne sont multiples ni de 5, ni de 3, ni de 11"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, inclusion-exclusion, complementaire, multiples, divisibilite]
adapted_from: null
see_also: ["41640"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60438 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 4 (Формула включений и исключений), задача 02.104"
  url: "https://problems.ru/view_problem_details_new.php?id=60438"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60438.html"
---

## Statement

Combien y a-t-il d'entiers de $1$ à $16\,500$ qui

a) ne sont pas divisibles par $5$ ;

b) ne sont divisibles ni par $5$, ni par $3$ ;

c) ne sont divisibles ni par $5$, ni par $3$, ni par $11$ ?

## Hints

1. a) Combien y a-t-il de multiples de $5$ entre $1$ et $16\,500$ ?
2. b) Si on retire les multiples de $5$ puis les multiples de $3$, qui a-t-on retiré deux fois ?
3. b) Les nombres retirés deux fois sont les multiples de $15$.
4. c) Même idée avec trois ensembles : retirer, ajouter les paires, retrancher le triple.

## Solution

Notons $N(d)$ le nombre de multiples de $d$ entre $1$ et $16\,500$ : c'est $16\,500 / d$ quand $d$ divise $16\,500$.

**a)** Il y a $N(5) = 3\,300$ multiples de $5$, donc $16\,500 - 3\,300 = 13\,200$ nombres non divisibles par $5$.

**b)** Il y a $N(3) = 5\,500$ multiples de $3$. Si on retire à $16\,500$ les $3\,300$ multiples de $5$ et les $5\,500$ multiples de $3$, on a retiré **deux fois** les multiples de $5$ et de $3$, c'est-à-dire les multiples de $15$ : il y en a $N(15) = 1\,100$. On les remet une fois :
$$16\,500 - 3\,300 - 5\,500 + 1\,100 = 8\,800 .$$

**c)** Il y a $N(11) = 1\,500$ multiples de $11$. En retirant les multiples de $5$, de $3$ et de $11$, on retire deux fois les multiples de $15$, de $55$ et de $33$, et trois fois les multiples de $165$. Les nombres de ces multiples sont $N(15) = 1\,100$, $N(55) = 300$, $N(33) = 500$, $N(165) = 100$. On corrige :
$$16\,500 - (3\,300 + 5\,500 + 1\,500) + (1\,100 + 300 + 500) - 100 = 8\,000 .$$

**Réponses : a) $13\,200$ ; b) $8\,800$ ; c) $8\,000$.**

*Contrôle.* Dans chaque bloc de $165 = 3 \times 5 \times 11$ nombres consécutifs, il y en a $2 \times 4 \times 10 = 80$ qui ne sont multiples d'aucun des trois (on choisit son reste modulo $3$, $5$ et $11$ en évitant $0$). Comme $16\,500 = 100 \times 165$, on retrouve $100 \times 80 = 8\,000$.
