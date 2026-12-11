---
id: "41258"
title: "Le programme de la première journée avec seize équipes"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, permutations, factorielle, double-comptage]
adapted_from: null
see_also: ["41302"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35628 ; источник на сайте не указан"
  url: "https://problems.ru/view_problem_details_new.php?id=35628"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35628.html"
---

## Statement

Seize équipes participent à un championnat de football. Le programme de la première journée consiste
à répartir les seize équipes en huit matchs. Pour chaque match, on précise **quelle équipe reçoit**
(joue à domicile) et quelle équipe se déplace. L'ordre dans lequel les matchs sont listés n'a pas
d'importance.

Combien de programmes différents est-il possible d'établir pour cette première journée ?

## Hints

1. Range les seize équipes en ligne dans un ordre quelconque, et forme les matchs $1$-$2$, $3$-$4$, …, $15$-$16$ (la première équipe de chaque couple reçoit). Combien de rangements ?
2. Un même programme est obtenu par plusieurs rangements. Combien, exactement ?
3. Quand on permute les couples entre eux, le programme ne change pas. Quand on échange les deux équipes d'un couple, il change : pourquoi ?

## Solution

**Rangements.** Rangeons les seize équipes en ligne : $16!$ façons. On forme les matchs avec les places
$(1,2)$, $(3,4)$, …, $(15,16)$, et dans chaque couple la première équipe reçoit. On obtient ainsi
un programme.

**Combien de fois chaque programme apparaît-il ?** Un programme est décrit par huit couples
(hôte, visiteur). Il est obtenu par exactement les rangements qui écrivent ces huit couples les
uns après les autres, dans un ordre quelconque : on peut permuter les huit couples de $8!$ façons,
et chaque permutation donne un rangement différent qui conduit au même programme. Échanger les deux
équipes à l'intérieur d'un couple, en revanche, changerait l'équipe qui reçoit : ce serait un
autre programme, il n'y a rien à diviser de ce côté.

Chaque programme est donc compté exactement $8!$ fois, et le nombre de programmes est
$$\frac{16!}{8!} = 16 \times 15 \times 14 \times \cdots \times 9 = 518\,918\,400 .$$

**Il y a $\dfrac{16!}{8!} = 518\,918\,400$ programmes possibles.**

## Going further

Avec quatre équipes, vérifie par un dessin que l'on trouve $\frac{4!}{2!} = 12$ programmes. Pourquoi
est-ce $3$ façons de former les matchs (sans hôte) multipliées par $2^2$ choix d'hôtes ?
