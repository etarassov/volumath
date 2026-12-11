---
id: "42223"
title: "Deux cents députés, deux cents bagarres : une commission de 67 députés sans bagarre"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, ensemble-independant, algorithme, optimisation, demonstration]
adapted_from: null
see_also: ["41412", "41501"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35163 ; источник не указан на странице задачи"
  url: "https://problems.ru/view_problem_details_new.php?id=35163"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35163.html"
---
## Statement

Un parlement compte $200$ députés. Pendant une séance, il y a eu $200$ bagarres, chacune entre deux députés.

Montrer qu'on peut former une commission de $67$ députés dont **aucun couple** ne s'est bagarré au cours de la séance.

## Hints

1. Commence avec tous les députés dans la commission, puis retire-en au fur et à mesure. Appelle « gênant » un député qui s'est bagarré avec au moins deux membres de la commission.
2. Retire les gênants un par un jusqu'à ce qu'il n'y en ait plus. À la fin, il reste $k$ députés qui ont eu entre eux $m$ bagarres. Que peux-tu dire de $k$ et $m$ ? Chaque député restant a eu au plus une bagarre avec les autres.
3. Compte combien de bagarres on perd à chaque retrait : au moins deux.
4. Combine les deux inégalités pour obtenir une borne sur $k - m$, puis retire un participant de chaque bagarre restante.

## Solution

**Un procédé.** On commence avec une commission formée des $200$ députés. On dit qu'un député est *gênant* s'il s'est bagarré avec **au moins deux** membres de la commission. Tant qu'il y a un député gênant dans la commission, on le retire. (Retirer un député peut rendre gênants d'autres députés moins gênants qu'avant, mais le processus se termine, car la commission diminue à chaque étape.)

À la fin, il reste $k$ députés dans la commission, et ils ont eu entre eux $m$ bagarres.

**Première inégalité : $k \ge 2m$.** À la fin, plus aucun député n'est gênant : chaque membre de la commission s'est bagarré avec au plus un autre membre. Les $m$ bagarres entre membres sont donc entre des couples de députés tous distincts : elles mettent en jeu $2m$ députés différents, donc $k \ge 2m$.

**Seconde inégalité : $200 - m \ge 2\,(200 - k)$.** Au départ, il y avait $200$ bagarres, toutes à l'intérieur de la commission. Quand on retire un député gênant, on supprime au moins deux bagarres entre membres de la commission (celles où il est en cause avec deux membres). On a retiré $200 - k$ députés ; le nombre de bagarres perdues est donc au moins $2(200 - k)$. Il en reste $m$, donc $200 - m \ge 2(200 - k)$.

**On combine.** En additionnant la première inégalité à la seconde : $k + (200 - m) \ge 2m + 2(200 - k)$, soit $3k - 3m \ge 200$, d'où
$$k - m \ge \frac{200}{3} = 66,\!67\ldots$$
Comme $k - m$ est un entier, $k - m \ge 67$.

**Dernière étape.** Dans la commission restante, il y a $m$ bagarres, entre des couples de députés tous distincts. Retirons un des deux députés de chaque bagarre : on retire $m$ députés, et il en reste $k - m \ge 67$. Ils ne se sont jamais bagarrés entre eux. En en gardant $67$, on a la commission voulue.
