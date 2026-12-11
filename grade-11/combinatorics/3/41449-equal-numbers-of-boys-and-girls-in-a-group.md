---
id: "41449"
title: "Autant de garçons que de filles dans un groupe"
grade: 11
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [denombrement, coefficients-binomiaux, bijection, sous-ensembles]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35399"
  url: "https://problems.ru/view_problem_details_new.php?id=35399"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35399.html"
---

## Statement

On dispose de $20$ personnes : $10$ garçons et $10$ filles. Combien y a-t-il de façons de former un groupe qui compte autant de garçons que de filles ?

(Le groupe vide, sans personne, est compté comme un groupe valable.)

## Hints

1. Si le groupe compte $k$ garçons, il compte aussi $k$ filles. Combien de groupes pour une valeur de $k$ fixée ? Que donne la somme sur $k$ ?
2. Pour obtenir une formule simple, remplace le choix de $k$ filles par le choix des $10 - k$ filles que l'on **laisse de côté**.
3. Que représente alors ensemble le choix des $k$ garçons et des $10 - k$ filles laissées ?

## Solution

**Première façon.** Si le groupe contient $k$ garçons ($0 \leq k \leq 10$), il contient $k$ filles, et il y a $\binom{10}{k} \times \binom{10}{k} = \binom{10}{k}^2$ tels groupes. Le total est $\displaystyle\sum_{k=0}^{10} \binom{10}{k}^2$.

**Une façon plus astucieuse.** Choisir $k$ filles parmi les $10$ revient à choisir les $10 - k$ filles que l'on ne prend pas : $\binom{10}{k} = \binom{10}{10-k}$. Donc le nombre de groupes ayant $k$ garçons et $k$ filles est aussi $\binom{10}{k}\binom{10}{10-k}$.

Or choisir $k$ garçons et $10 - k$ filles revient à choisir **$10$ personnes parmi les $20$** : de $10$ personnes quelconques, on lit $k$ garçons et $10 - k$ filles pour un certain $k$. Réciproquement, un tel choix de $10$ personnes donne le groupe formé de ses $k$ garçons et des $k$ filles qui n'ont pas été choisies. Cette correspondance associe à chaque groupe équilibré un unique ensemble de $10$ personnes, et réciproquement : il y a autant de groupes équilibrés que de façons de choisir $10$ personnes parmi $20$.

$$\sum_{k=0}^{10} \binom{10}{k}^2 = \binom{20}{10} = 184\,756.$$

**Il y a $\binom{20}{10} = 184\,756$ groupes équilibrés.**
