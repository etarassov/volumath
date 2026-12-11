---
id: "41622"
title: "Beaucoup de carrés avec les mêmes chiffres"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [principe-des-tiroirs, denombrement, carres, chiffres, majoration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65675 ; Московская математическая олимпиада, LXXIX (2016), 9 класс, задача 5 (автор Евдокимов М.А.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65675"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65675.html"
---

## Statement

Existe-t-il un nombre de $2016$ chiffres tel qu'en permutant ses chiffres on puisse obtenir
$2016$ carrés parfaits différents, tous de $2016$ chiffres ?

## Hints

1. Ne cherche pas d'exemple : compte. Combien y a-t-il de carrés parfaits de $2016$ chiffres,
   au moins ?
2. Deux nombres s'obtiennent l'un de l'autre par permutation des chiffres quand ils utilisent les
   mêmes chiffres, le même nombre de fois. Combien y a-t-il de « sacs de chiffres » possibles,
   au plus ?
3. Range les carrés dans les sacs, et applique le principe des tiroirs.

## Solution

**Beaucoup de carrés.** Un nombre de $2016$ chiffres est compris entre $10^{2015}$ et $10^{2016}$.
Le carré $k^2$ a $2016$ chiffres quand $10^{2015} \leq k^2 < 10^{2016}$, c'est-à-dire quand

$$\sqrt{10} \times 10^{1007} \leq k < 10^{1008} .$$

Comme $\sqrt{10} < 4$, tous les entiers $k$ de $4 \times 10^{1007}$ à $10^{1008} - 1$ conviennent.
Il y en a $6 \times 10^{1007}$, donc il y a plus de $10^{1007}$ carrés de $2016$ chiffres.

**Peu de sacs de chiffres.** Appelons *sac* d'un nombre de $2016$ chiffres la liste du nombre de
$0$, de $1$, …, de $9$ qu'il contient. Deux nombres de même sac s'obtiennent l'un de l'autre en
permutant les chiffres. Un sac est donné par dix nombres, chacun entre $0$ et $2016$, donc
$2017$ valeurs possibles pour chacun. Il y a au plus

$$2017^{10} < (10^4)^{10} = 10^{40}$$

sacs différents.

**Les tiroirs.** Rangeons les plus de $10^{1007}$ carrés de $2016$ chiffres dans au plus $10^{40}$
sacs. Si chaque sac contenait au plus $2015$ carrés, il y aurait au plus
$2015 \times 10^{40} < 10^{44}$ carrés, ce qui est faux. Donc un sac contient au moins $2016$
carrés (et même bien plus).

Prenons l'un de ces carrés : en permutant ses chiffres, on obtient tous les autres carrés du même
sac, qui ont tous $2016$ chiffres.

**Oui, un tel nombre existe.**

## Going further

Ce raisonnement ne fournit aucun exemple : c'est une preuve d'existence pure. Il montre en fait
qu'un même sac contient plus de $10^{960}$ carrés.
