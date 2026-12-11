---
id: "42028"
title: "Partager m tablettes entre n élèves, en cassant chaque tablette au plus une fois"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 50
tags: [graphe, connexite, partage, divisibilite, demonstration, construction]
adapted_from: null
see_also: ["42026", "42027"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98111 ; « Квант », 1992, № 3, М1335 ; Турнир городов, 13-й (1991/92), осенний тур, основной вариант, 8-9 класс et 10-11 класс, задача 7 (Чеканов Ю.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98111"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98111.html"
---

## Statement

$n$ élèves veulent se partager **équitablement** $m$ tablettes de chocolat identiques. Chaque tablette peut être cassée **au plus une fois** (en deux morceaux de taille quelconque) ; on peut aussi la donner entière.

1. Pour quelles valeurs de $n$ est-ce possible quand $m = 9$ ?
2. Pour quelles valeurs de $n$ et $m$ est-ce possible ?

## Hints

1. Si $n \le m$, essayez d'aligner toutes les tablettes en une longue bande, puis de la découper en $n$ parts égales.
2. Dessinez un point par élève et un trait entre deux élèves qui reçoivent chacun un morceau de la même tablette cassée. Regardez un groupe d'élèves reliés entre eux.
3. Si $n > m$, notez $d = n - m$. Montrez que $d$ doit diviser $m$.

## Solution

**Réponse.** C'est possible si et seulement si $n \le m$, ou bien $n > m$ et $n - m$ divise $m$. Pour $m = 9$ : $n = 1, 2, \ldots, 9$, puis $n = 10, 12, 18$.

**Cas $n \le m$ : c'est possible.** Prenons comme unité de longueur le $n$-ième d'une tablette : chaque tablette mesure $n$. Alignons les $m$ tablettes bout à bout : cela fait une bande de longueur $mn$, que l'on coupe en $n$ parts de longueur $m$. Chaque élève reçoit donc la quantité $m$ (soit $\frac{m}{n}$ tablette), ce qui est équitable. Deux coupes consécutives sont distantes de $m \ge n$ ; or une tablette est un intervalle de longueur $n$, qui ne peut donc pas contenir deux coupes distinctes dans son intérieur (leur distance serait strictement inférieure à $n$). Chaque tablette est cassée au plus une fois.

**Cas $n = m + d$ avec $d$ qui divise $m$ : c'est possible.** La même construction marche : chaque tablette mesure $n$, chaque part $m = n - d$. Comme $d$ divise $m$ et $n = m + d$, $d$ divise $n$. Les extrémités de tablettes sont à des multiples de $n$, donc de $d$, et les coupes à des multiples de $m$, donc de $d$. Une coupe à l'intérieur d'une tablette est donc à distance **au moins $d$** des deux bords de la tablette. Deux coupes dans la même tablette découperaient entre elles un morceau de longueur au plus $n - 2d$, qui est strictement plus petit que $m = n - d$ : impossible, car deux coupes consécutives sont distantes de $m$. Chaque tablette est donc cassée au plus une fois.

**Cas $n > m$ avec $d = n - m$ qui ne divise pas $m$ : c'est impossible.** Supposons un partage possible. Dessinons un point par élève et un trait entre deux élèves qui reçoivent chacun un morceau d'une même tablette cassée. Chaque élève reçoit en tout $\frac{m}{n} < 1$ tablette. Prenons un groupe d'élèves reliés entre eux : $n'$ élèves, qui se partagent exactement $m'$ tablettes (toutes les tablettes dont un morceau leur revient sont intégralement à eux). Il y a $m' = n' \cdot \frac{m}{n} < n'$. Mais le groupe est relié : il y a au moins $n' - 1$ traits, donc au moins $n' - 1$ tablettes cassées, donc $m' \ge n' - 1$. Comme $m'$ est un entier avec $n' - 1 \le m' < n'$, on a $m' = n' - 1$. Alors $\frac{m}{n} = \frac{n' - 1}{n'}$, donc $n' = \frac{n}{n - m} = \frac{n}{d}$ : $d$ divise $n$, donc $d$ divise $n - d = m$. C'est une contradiction.

**Pour $m = 9$.** Si $n \le 9$, c'est possible. Si $n > 9$, il faut $n - 9 \mid 9$, donc $n - 9 \in \{1, 3, 9\}$ et $n \in \{10, 12, 18\}$. Les valeurs possibles de $n$ sont donc $1, 2, \ldots, 10, 12, 18$.
