---
id: "41766"
title: "Tous les entiers de n à n + 100"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [permutations, somme, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97983 ; Турнир городов, X турнир (1988/1989), осенний тур, основной вариант, 7-8 класс, задача 3"
  url: "https://problems.ru/view_problem_details_new.php?id=97983"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/97983.html"
---

## Statement

On écrit les nombres $1, 2, 3, \ldots, n$ dans un certain ordre : $a_1, a_2, \ldots, a_n$. On forme la somme
$$S = \frac{a_1}{1} + \frac{a_2}{2} + \cdots + \frac{a_n}{n}.$$

Trouver un entier $n$ tel que, quand on essaie tous les ordres possibles, on obtienne pour $S$ **tous** les entiers de $n$ à $n + 100$.

## Hints

1. Que vaut $S$ quand les nombres sont rangés dans l'ordre naturel ?
2. Échangez deux nombres $k$ et $2k$. De combien la somme $S$ change-t-elle ?
3. Combien de paires disjointes de la forme $\{k, 2k\}$ vous faut-il pour atteindre $n + 100$ ?

## Solution

Si les nombres sont rangés dans l'ordre naturel, chaque fraction vaut $1$ et $S = n$.

Échangeons maintenant les nombres $k$ et $2k$, c'est-à-dire plaçons $2k$ à la position $k$ et $k$ à la position $2k$. Les deux fractions qui changent valaient $\frac{k}{k} + \frac{2k}{2k} = 2$ ; elles valent maintenant $\frac{2k}{k} + \frac{k}{2k} = 2 + \frac{1}{2}$. La somme $S$ augmente donc de $\frac{1}{2}$.

Si on fait cet échange pour $2m$ paires $\{k, 2k\}$ **disjointes** (aucun nombre n'appartient à deux paires), la somme augmente de $2m \times \frac{1}{2} = m$ et vaut $n + m$.

Pour obtenir $n + m$ avec tout $m$ de $0$ à $100$, il faut donc pouvoir disposer de $200$ paires disjointes $\{k, 2k\}$. Les paires $\{k, 2k\}$ avec $k$ **impair** sont disjointes (les premiers nombres sont impairs, les seconds $2k$ sont pairs et valent deux fois un impair, donc deux paires distinctes n'ont jamais de nombre commun). Il y en a autant que d'entiers impairs $k$ tels que $2k \leqslant n$.

Pour $n = 798$ : les $k$ impairs de $1$ à $399$ sont au nombre de $200$, et $2k \leqslant 798$. On dispose donc des $200$ paires $\{1, 2\}, \{3, 6\}, \{5, 10\}, \ldots, \{399, 798\}$. En échangeant $2m$ d'entre elles, on obtient $S = 798 + m$ pour tout $m$ de $0$ à $100$.

**Réponse : $n = 798$ convient (tout entier plus grand aussi).**
