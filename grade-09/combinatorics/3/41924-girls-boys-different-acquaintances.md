---
id: "41924"
title: "Plus de filles que de garçons, et des connaissances toutes différentes"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe, degre, double-comptage, parite, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98326 ; Турнир городов, 18-й (1996/1997), осенний тур, тренировочный вариант, 10-11 класс, задача 4 (auteur Васильев Н.Б.) ; задача 98315 en est les cas $n = 9$ et $n = 10$"
  url: "https://problems.ru/view_problem_details_new.php?id=98326"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98326.html"
---

## Statement

Dans une assemblée de $n + 1$ filles et $n$ garçons, avec $n > 1$, chaque fille connaît un nombre de garçons **différent** de celui des autres filles, et tous les garçons connaissent le **même** nombre de filles. (La relation « se connaître » est réciproque.)

Pour quelles valeurs de $n$ cela peut-il arriver ?

## Hints

1. Combien de garçons une fille peut-elle connaître, au minimum et au maximum ? Combien de valeurs possibles ? Et combien de filles ?
2. Toutes les valeurs possibles sont donc prises, chacune une fois. Combien y a-t-il, au total, de couples fille-garçon qui se connaissent ?
3. Si tous les garçons connaissent autant de filles, combien chaque garçon en connaît-il ? Quelle condition cela impose-t-il à $n$ ?
4. Pour $n$ impair, regroupe les filles par paires : la fille qui connaît $k$ garçons avec celle qui en connaît $n - k$.

## Solution

**La réponse : exactement pour les $n$ impairs.**

**Une condition nécessaire.** Une fille connaît entre $0$ et $n$ garçons : cela fait $n + 1$ valeurs possibles. Comme il y a $n + 1$ filles qui connaissent toutes un nombre différent de garçons, **toutes** les valeurs $0, 1, 2, \ldots, n$ apparaissent exactement une fois.

Comptons de deux façons le nombre $P$ de couples (fille, garçon) qui se connaissent. En regardant les filles, on obtient
$$P = 0 + 1 + 2 + \cdots + n = \frac{n(n+1)}{2}.$$
En regardant les garçons, chacun connaît le même nombre $g$ de filles, donc $P = n \times g$. Ainsi
$$n g = \frac{n(n+1)}{2}, \quad \text{donc} \quad g = \frac{n+1}{2}.$$
Le nombre $g$ est un entier : $n + 1$ est pair, donc **$n$ est impair**.

**Une construction pour $n$ impair.** Écrivons $n = 2m + 1$ et numérotons les garçons de $1$ à $n$. Regroupons les $n + 1 = 2m + 2$ filles en $m + 1$ paires. Pour $k = 0, 1, \ldots, m$, dans la $k$-ième paire :

- la première fille connaît les garçons numéros $1, 2, \ldots, k$ (donc $k$ garçons) ;
- la seconde connaît tous les autres garçons, ceux numéros $k + 1, \ldots, n$ (donc $n - k$ garçons).

Les nombres de garçons connus sont $k$ et $n - k$ pour $k = 0, \ldots, m$ : ce sont les $n + 1$ nombres $0, 1, \ldots, n$, tous différents. Dans chaque paire, chaque garçon est connu d'**exactement une** des deux filles. Un garçon connaît donc exactement une fille par paire, soit $m + 1$ filles : le même nombre pour tous les garçons.

**Conclusion.** C'est possible si et seulement si $n$ est impair.

## Going further

Avec $10$ filles et $9$ garçons, est-ce possible ? Et avec $11$ filles et $10$ garçons ? Réponds à l'aide de ce qui précède.
