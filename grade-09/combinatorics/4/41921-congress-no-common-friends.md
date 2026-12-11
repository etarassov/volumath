---
id: "41921"
title: "Au congrès, deux savants de même popularité n'ont pas d'ami commun"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [graphe, degre, amities, principe-extremal, maximum]
adapted_from: null
see_also: ["41922"]
same_as: ["7731"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79293 ; Московская математическая олимпиада, 37-я (1974), 10 класс, 2-й тур, задача 4 ; журнал «Квант», 1974, № 10, задача М288 (автор Конягин С.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=79293"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/79293.html"
---

## Statement

Des savants se réunissent en congrès. Certains sont amis (l'amitié est réciproque), et **au moins deux sont amis**. On remarque que deux savants qui ont le même nombre d'amis au congrès n'ont **aucun ami commun**.

Montrer qu'il y a au congrès un savant qui a exactement **un seul** ami.

## Hints

1. Prends un savant qui a le plus d'amis possible. Combien en a-t-il ? Appelle ce nombre $N$.
2. Que peut-on dire du nombre d'amis de chacun de ses $N$ amis ? Entre quelles valeurs ?
3. Ces $N$ amis ont-ils des nombres d'amis tous différents ? Pourquoi ?

## Solution

Prenons un savant $A$ qui a le plus grand nombre d'amis, et notons $N$ ce nombre. Comme au moins deux savants sont amis, $N \geq 1$.

Regardons les $N$ amis de $A$.

- Chacun a **au moins un ami** : $A$. Il a donc au moins $1$ ami.
- Aucun n'a plus d'amis que $A$ : il a au plus $N$ amis.
- Deux amis de $A$ ont en commun un ami, $A$ lui-même. Ils ne peuvent donc **pas** avoir le même nombre d'amis : leurs nombres d'amis sont tous différents.

Les $N$ amis de $A$ ont donc des nombres d'amis tous différents, choisis parmi les $N$ valeurs $1, 2, \ldots, N$. Ils prennent donc chacune de ces valeurs exactement une fois. En particulier, **l'un d'eux a exactement un ami** (et c'est $A$).

**Conclusion.** Il existe un savant qui n'a qu'un seul ami.

## Going further

Montre qu'on ne peut pas se passer de l'hypothèse « au moins deux savants sont amis » : trouve un congrès où la propriété de l'énoncé est vraie sans que personne n'ait exactement un ami.
