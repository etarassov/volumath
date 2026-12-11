---
id: "42304"
title: "Quarante convives et leurs connaissances communes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [graphe, parite, raisonnement-par-l-absurde, principe-des-tiroirs]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65093 ; Олимпиада имени Леонарда Эйлера (8 классы), 3-я олимпиада, 2011, задача 2 (Автор: Шаповалов А.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65093"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65093.html"
---

## Statement

Quarante personnes sont assises autour d'une table ronde. Certaines se connaissent (la connaissance est réciproque).

Peut-il arriver que :

- deux personnes séparées par un nombre **pair** de personnes (en comptant d'un côté ou de l'autre de la table : c'est la même parité) aient toujours une connaissance commune assise à cette table ;
- deux personnes séparées par un nombre **impair** de personnes n'aient jamais de connaissance commune ?

## Hints

1. Numérotez les places de $1$ à $40$ autour de la table. Quand deux personnes sont-elles séparées par un nombre pair de personnes ? Regardez la parité de leurs numéros.
2. Raisonnez par l'absurde et fixez une personne $A$. Comparez-la à toutes les personnes de parité opposée à la sienne.
3. Montrez que les connaissances communes de $A$ avec ces vingt personnes sont toutes différentes.

## Solution

**Non, cela ne peut pas arriver.**

Numérotons les personnes de $1$ à $40$ dans le sens des aiguilles d'une montre. Si deux personnes ont pour numéros $i < j$, il y a $j - i - 1$ personnes entre elles d'un côté. Ce nombre est pair si et seulement si $j - i$ est impair, c'est-à-dire si les deux numéros sont de **parités différentes**. (Comme $40$ est pair, la parité est la même de l'autre côté de la table.)

Supposons que la situation décrite existe. Elle s'écrit donc :

- deux personnes dont les numéros sont de parités **différentes** ont une connaissance commune ;
- deux personnes dont les numéros ont la **même** parité n'ont aucune connaissance commune.

Fixons une personne $A$. Il y a $20$ personnes dont le numéro a la parité opposée à celui de $A$ ; chacune a une connaissance commune avec $A$. Notons $C_P$ cette connaissance commune de $A$ et d'une telle personne $P$.

Les $20$ personnes $C_P$ sont **toutes différentes**. En effet, si $C_P = C_Q$ pour deux personnes $P \neq Q$ de parité opposée à celle de $A$, alors $P$ et $Q$ ont même parité et une connaissance commune $C_P$, ce qui est interdit.

Prenons maintenant trois de ces vingt personnes $C_P$. Chacune connaît $A$, donc deux quelconques d'entre elles ont $A$ pour connaissance commune, et leurs numéros sont de parités différentes. Mais trois numéros ne peuvent pas être deux à deux de parités différentes : il n'y a que deux parités. C'est une contradiction. $\blacksquare$
