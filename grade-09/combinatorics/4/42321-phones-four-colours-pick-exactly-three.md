---
id: "42321"
title: "Quatre couleurs de fils, trois couleurs seulement"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [graphe, coloriage, principe-extremal, raisonnement-par-l-absurde]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109813 ; Всероссийская олимпиада по математике, 2004, 9 класс, задача 04.5.9.6 (Автор: Берлов С.Л.)"
  url: "https://problems.ru/view_problem_details_new.php?id=109813"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/109813.html"
---

## Statement

Dans le bureau du président se trouvent $2004$ téléphones. Chaque paire de téléphones est reliée par un fil, qui est de l'une des **quatre** couleurs. On sait que les quatre couleurs sont présentes.

Peut-on toujours choisir quelques téléphones de façon que les fils qui les relient entre eux soient d'**exactement trois** couleurs ?

## Hints

1. Parmi les groupes de téléphones dont les fils contiennent les quatre couleurs, choisissez-en un qui a le moins de téléphones possible.
2. Retirez un téléphone de ce groupe. Il manque alors au moins une couleur. Si elle est seule à manquer, c'est gagné.
3. Sinon, au moins deux couleurs ne se trouvent que sur les fils qui partent du téléphone retiré. Regardez le triangle formé par ce téléphone et les deux extrémités de ces deux fils.

## Solution

**Oui, c'est toujours possible.**

Parmi tous les groupes de téléphones dont les fils (entre les téléphones du groupe) portent les quatre couleurs, choisissons-en un, $S$, qui a **le moins de téléphones possible** (il en existe, par exemple tous les téléphones). Retirons un téléphone $v$ de $S$ : le groupe $S \setminus \{v\}$ ne contient plus les quatre couleurs, par minimalité.

- Si les fils de $S \setminus \{v\}$ portent exactement trois couleurs, on a trouvé un groupe qui convient.
- Sinon, il y a au plus deux couleurs dans $S \setminus \{v\}$, donc au moins deux couleurs, disons $c_1$ et $c_2$, n'existaient dans $S$ que sur les fils partant de $v$. Il y a donc des téléphones $a$ et $b$ de $S$ tels que le fil $va$ est de couleur $c_1$ et le fil $vb$ de couleur $c_2$. Le fil $ab$ joint deux téléphones de $S \setminus \{v\}$ : sa couleur n'est ni $c_1$ ni $c_2$ (ces couleurs n'apparaissent pas dans $S \setminus \{v\}$). Les trois fils du triangle $v, a, b$ ont donc trois couleurs différentes $c_1, c_2$ et celle de $ab$. Le groupe $\{v, a, b\}$ convient : ses fils portent exactement trois couleurs.

Dans les deux cas, on trouve un groupe de téléphones dont les fils portent exactement trois couleurs. $\blacksquare$
