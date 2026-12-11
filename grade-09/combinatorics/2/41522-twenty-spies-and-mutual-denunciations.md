---
id: "41522"
title: "Vingt espions et des dénonciations réciproques"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [paires, principe-des-tiroirs, double-comptage]
adapted_from: null
see_also: ["41545"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 66005 ; Московская математическая регата, 2016/17, 11 класс, задача 11.3.3"
  url: "https://problems.ru/view_problem_details_new.php?id=66005"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/66005.html"
---

## Statement

Il était une fois vingt espions. Chacun d'eux a écrit une dénonciation contre dix de ses collègues.

Démontrer qu'au moins dix paires d'espions se sont dénoncés mutuellement.

## Hints

1. Compte les dénonciations et les paires d'espions.
2. Dans une paire, il peut y avoir $0$, $1$ ou $2$ dénonciations. Appelle $k$ le nombre de paires où il y en a $2$.
3. Majore le nombre total de dénonciations en fonction de $k$.

## Solution

**Les dénonciations.** Chacun des $20$ espions en dénonce $10$, il y a donc $20 \times 10 = 200$ dénonciations.

**Les paires.** Le nombre de paires d'espions est $20 \times 19 : 2 = 190$.

**Répartir les dénonciations dans les paires.** Chaque dénonciation concerne une paire : le dénonciateur et le dénoncé. Dans une paire, il y a au plus $2$ dénonciations, une dans chaque sens. Notons $k$ le nombre de paires où il y en a $2$, c'est-à-dire de paires qui se sont dénoncées mutuellement. Les $190 - k$ autres paires portent au plus une dénonciation chacune. Donc

$$200 \leq 2k + (190 - k) = 190 + k,$$

d'où $k \geq 10$.

**Réponse.** Au moins dix paires d'espions se sont dénoncés mutuellement.

## Going further

Peut-il y en avoir exactement dix ? Oui : il faut que toutes les autres paires portent exactement une dénonciation. On peut par exemple placer les vingt espions en cercle et faire dénoncer à chacun les dix espions qui le suivent dans le sens des aiguilles d'une montre. Chaque espion et celui qui lui est diamétralement opposé (dix places plus loin) se dénoncent mutuellement, ce qui fait $10$ paires, et toutes les autres paires portent une seule dénonciation.
