---
id: "41506"
title: "Dix lancers sans jamais deux faces de suite"
grade: 9
theme: probability-statistics
difficulty: 3
duration_min: 25
tags: [probabilite, denombrement, recurrence, fibonacci, reformulation]
adapted_from: null
see_also: []
same_as: ["2618"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65289 ; Заочная олимпиада по теории вероятностей и статистике, 2009, задача 13"
  url: "https://problems.ru/view_problem_details_new.php?id=65289"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65289.html"
---

## Statement

On lance une pièce équilibrée $10$ fois de suite.

Quelle est la probabilité de n'obtenir jamais deux « face » consécutifs ?

## Hints

1. Il y a $2^{10} = 1024$ suites de résultats, toutes également probables. Il s'agit de compter les « bonnes » suites, celles sans deux faces consécutifs.
2. Note $f(n)$ le nombre de bonnes suites de $n$ lancers. Calcule $f(1)$, $f(2)$, $f(3)$ à la main.
3. Une bonne suite de $n$ lancers se termine soit par « pile », soit par « face ». Si elle se termine par « face », que peut-on dire de l'avant-dernier lancer ?

## Solution

Les $2^{10} = 1024$ suites de $10$ résultats sont équiprobables. Il faut compter les bonnes suites. Écrivons P pour pile et F pour face.

**Petits cas.** Pour $n$ lancers, notons $f(n)$ le nombre de bonnes suites.

- $n = 1$ : P et F, donc $f(1) = 2$.
- $n = 2$ : PP, PF, FP (FF est interdit), donc $f(2) = 3$.

**Une relation.** Prenons une bonne suite de $n \geq 3$ lancers.

- Si elle se termine par P, ce qui précède est une bonne suite de $n - 1$ lancers, quelconque : il y a $f(n-1)$ telles suites.
- Si elle se termine par F, l'avant-dernier lancer est forcément P, et ce qui précède ces deux derniers lancers est une bonne suite de $n - 2$ lancers, quelconque : il y a $f(n-2)$ telles suites.

Donc $f(n) = f(n-1) + f(n-2)$.

**Calcul.** On obtient successivement

$$f(3) = 5, \quad f(4) = 8, \quad f(5) = 13, \quad f(6) = 21, \quad f(7) = 34, \quad f(8) = 55, \quad f(9) = 89, \quad f(10) = 144.$$

**La probabilité.** Elle vaut

$$\frac{144}{1024} = \frac{9}{64} \approx \text{0,14}.$$

**Réponse.** La probabilité est $\frac{9}{64}$, soit environ $14\,\%$.

## Going further

On peut aussi compter selon le nombre $k$ de faces. On aligne les $10 - k$ piles ; ils laissent $11 - k$ places (entre deux piles ou aux deux bouts), et on doit mettre les $k$ faces dans $k$ places différentes. Le nombre de bonnes suites est donc

$$\binom{11}{0} + \binom{10}{1} + \binom{9}{2} + \binom{8}{3} + \binom{7}{4} + \binom{6}{5} = 1 + 10 + 36 + 56 + 35 + 6 = 144.$$

C'est le même problème que celui des mots écrits avec A et B sans deux A consécutifs : seul l'habillage change.
