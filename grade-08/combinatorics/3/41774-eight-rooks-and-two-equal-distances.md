---
id: "41774"
title: "Huit tours et deux distances égales"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [principe-des-tiroirs, echiquier, tours, distance, paires]
adapted_from: null
see_also: ["0154"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109770 ; Всероссийская олимпиада по математике, 2002, 5-й вариант, 9 класс, задача 02.5.9.5 (автор Д. Ю. Кузнецов)"
  url: "https://problems.ru/view_problem_details_new.php?id=109770"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109770.html"
---

## Statement

Huit tours sont posées sur un échiquier de $8 \times 8$ cases de façon qu'aucune n'en attaque une autre. La distance entre deux tours est la distance entre les centres de leurs cases.

Montrer que, parmi les distances entre les tours prises deux à deux, il y en a deux qui sont égales.

## Hints

1. Combien de paires de tours y a-t-il ?
2. Si deux tours sont sur des lignes différentes et des colonnes différentes, de quoi est faite la distance au carré ? Avec le théorème de Pythagore, quelles valeurs peut-elle prendre ?
3. Combien de valeurs différentes obtient-on pour $a^2 + b^2$ avec $a$ et $b$ entre $1$ et $7$ ? Attention : deux de ces valeurs sont égales.

## Solution

Deux tours qui ne s'attaquent pas sont sur des lignes différentes et des colonnes différentes. Si les centres de leurs cases sont séparés de $a$ cases en ligne et de $b$ cases en colonne, avec $a$ et $b$ entiers compris entre $1$ et $7$, le théorème de Pythagore donne le carré de leur distance :
$$d^2 = a^2 + b^2.$$

Comptons les valeurs possibles de $a^2 + b^2$. L'ordre de $a$ et $b$ n'importe pas : on peut supposer $a \leqslant b$. Il y a $7$ choix pour $a = b$, et $\binom{7}{2} = 21$ choix avec $a < b$, soit $28$ couples. Mais deux d'entre eux donnent la même valeur : $1^2 + 7^2 = 50 = 5^2 + 5^2$. Il y a donc **au plus $27$ valeurs différentes** pour le carré de la distance.

Or il y a $\binom{8}{2} = 28$ paires de tours. On a $28$ paires pour au plus $27$ valeurs : d'après le principe des tiroirs, deux paires ont le même carré de distance, donc la même distance.

**Conclusion : parmi les distances entre les tours, deux sont égales.**
