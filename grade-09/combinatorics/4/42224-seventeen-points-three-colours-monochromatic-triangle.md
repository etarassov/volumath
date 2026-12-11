---
id: "42224"
title: "Dix-sept points, trois couleurs : un triangle d'une seule couleur"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [principe-des-tiroirs, graphe, coloriage, disjonction-de-cas, demonstration]
adapted_from: null
see_also: ["0235"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30816 ; книга Автор Генкин С.А., Итенберг И.В., Фомин Д.В. Год издания 1994 Название Ленинградские математические кружки глава Номер 13 Название Графы-2 задача Номер 038 ; книга Автор Иванов С.В. Название Математический кружок глава Номер 5 Название Графы"
  url: "https://problems.ru/view_problem_details_new.php?id=30816"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30816.html"
---
## Statement

On place $17$ points dans le plan et on relie chaque couple de points par un segment. Chaque segment est colorié en rouge, en bleu ou en vert.

Montrer qu'il existe trois points dont les trois segments qui les relient deux à deux sont de la **même** couleur.

## Hints

1. Prends un point $P$. Il envoie $16$ segments. Combien d'entre eux ont la même couleur, au minimum ?
2. Suppose que six de ces segments soient rouges, et regarde les six extrémités. Si deux de ces points sont reliés par un segment rouge, que se passe-t-il ?
3. Sinon, les segments entre ces six points n'ont que deux couleurs : le problème est ramené à celui de six personnes (trois amis ou trois inconnus).

## Solution

**Un point $P$ et ses seize segments.** Prenons un point $P$. Il est relié aux $16$ autres points, chacun par un segment de l'une des trois couleurs. Si chaque couleur servait au plus $5$ fois, on aurait au plus $3 \times 5 = 15$ segments, or il y en a $16$. Une couleur, disons le rouge, apparaît donc au moins $6$ fois. Soient $Q_1, \ldots, Q_6$ six points reliés à $P$ par un segment rouge.

**Les segments entre $Q_1, \ldots, Q_6$.**

- Si l'un d'eux est rouge, disons $Q_iQ_j$, alors $P Q_i Q_j$ est un triangle dont les trois côtés sont rouges. C'est gagné.
- Sinon, les segments entre ces six points n'ont que deux couleurs possibles : bleu et vert. Il faut montrer que, parmi six points dont les segments sont bleus ou verts, il existe un triangle d'une seule couleur.

**Six points, deux couleurs.** Prenons un de ces points $R$. Il est relié aux cinq autres, par des segments bleus ou verts ; l'une des deux couleurs, disons le bleu, apparaît au moins trois fois (sinon on aurait au plus $2 + 2 = 4$ segments). Soient $S_1, S_2, S_3$ trois points reliés à $R$ par un segment bleu.

- Si l'un des segments $S_1S_2$, $S_2S_3$, $S_1S_3$ est bleu, il forme avec $R$ un triangle bleu.
- Sinon, les trois segments $S_1S_2$, $S_2S_3$, $S_1S_3$ sont verts, et $S_1S_2S_3$ est un triangle vert.

**Conclusion.** Dans tous les cas, il existe un triangle dont les trois côtés ont la même couleur.
