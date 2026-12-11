---
id: "42216"
title: "Deux villes ont toujours une destination commune"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, graphe-oriente, maximum, raisonnement-par-l-absurde, accessibilite]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 66147 ; олимпиада Название Всероссийская олимпиада по математике год Вариант 2016/2017 этап Вариант 4 класс Класс 9 задача Номер 9.1"
  url: "https://problems.ru/view_problem_details_new.php?id=66147"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/66147.html"
---
## Statement

Dans un pays, certains couples de villes sont reliés par des vols directs à sens unique (entre deux villes, il y a au plus un vol). On dit que la ville $A$ est **accessible** depuis la ville $B$ si l'on peut aller de $B$ à $A$ en avion, éventuellement avec des correspondances. Une ville est accessible depuis elle-même.

On sait que pour deux villes quelconques $P$ et $Q$, il existe une ville $R$ pour laquelle $P$ et $Q$ sont toutes deux accessibles : autrement dit, depuis $R$ on peut aller à $P$ et on peut aller à $Q$.

Montrer qu'il existe une ville depuis laquelle toutes les villes du pays sont accessibles.

## Hints

1. Pour chaque ville $X$, compte les villes accessibles depuis $X$. Il y en a un nombre maximal : choisis une ville $A$ qui réalise ce maximum.
2. Suppose qu'une ville $B$ ne soit pas accessible depuis $A$. Applique l'hypothèse à $A$ et $B$.
3. Compare le nombre de villes accessibles depuis la ville $R$ ainsi obtenue à celui depuis $A$.

## Solution

Pour chaque ville $X$, notons $N(X)$ le nombre de villes accessibles depuis $X$ (y compris $X$). Les valeurs de $N(X)$ sont des entiers entre $1$ et le nombre de villes ; il y a donc une ville $A$ pour laquelle $N(A)$ est maximal.

Montrons que toutes les villes sont accessibles depuis $A$. Supposons, par l'absurde, qu'une ville $B$ ne le soit pas.

Appliquons l'hypothèse aux villes $A$ et $B$ : il existe une ville $R$ depuis laquelle on peut aller à $A$ et à $B$. Alors, depuis $R$ :

- on atteint $B$, qui n'était pas accessible depuis $A$ ;
- on atteint $A$, donc aussi toutes les villes accessibles depuis $A$ (en allant d'abord à $A$, puis plus loin).

Les villes accessibles depuis $R$ comprennent donc toutes les villes accessibles depuis $A$, plus la ville $B$ : $N(R) \ge N(A) + 1$. C'est impossible, car $N(A)$ est maximal.

**Conclusion.** Toutes les villes sont accessibles depuis $A$.
