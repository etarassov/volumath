---
id: "41523"
title: "Six poids parmi vingt-six"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [principe-des-tiroirs, sous-ensembles, denombrement, somme, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78598 ; Московская математическая олимпиада, 29-я (1966), 9-11 классы, 2-й тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=78598"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78598.html"
---

## Statement

On dispose de $26$ poids de $1, 2, \ldots, 26$ grammes.

a) Choisir six de ces poids de façon qu'on ne puisse pas former deux tas disjoints (non vides) de même masse avec les poids choisis.

b) Montrer qu'on ne peut pas choisir sept poids ayant la même propriété.

## Hints

1. a) Prendre des poids assez grands et assez différents. Essayer $26, 25, 24, \ldots$ et vérifier que toutes les sommes de sous-ensembles sont différentes.
2. b) Si deux sous-ensembles différents ont la même masse, peut-on en déduire deux tas disjoints de même masse ?
3. b) Parmi sept poids, combien de sous-ensembles contiennent de $1$ à $4$ poids ? Quelles sommes peuvent-ils avoir au plus ?

## Solution

**a)** Les poids $26, 25, 24, 22, 19, 11$ conviennent : on vérifie que les $2^6 - 1 = 63$ sous-ensembles non vides ont tous des masses différentes (on peut le faire avec un tableau, en ajoutant les poids un par un dans l'ordre $11, 19, 22, 24, 25, 26$). Si deux sous-ensembles différents ont des masses différentes, deux tas disjoints, qui sont deux sous-ensembles différents, n'ont jamais la même masse.

**b)** Supposons qu'on ait choisi sept poids. 

**Lemme.** Si deux sous-ensembles *différents* $P$ et $Q$ de ces poids ont la même masse, alors on peut former deux tas disjoints de même masse. En effet, retirons de chacun les poids qu'ils ont en commun : les masses restent égales, les deux tas $P \setminus Q$ et $Q \setminus P$ sont disjoints, et aucun n'est vide (s'il était vide, l'autre aurait une masse nulle, ce qui est impossible car un poids a une masse positive).

**Comptage.** Parmi les sept poids, considérons les sous-ensembles de $1$, $2$, $3$ ou $4$ poids. Il y en a $7 + 21 + 35 + 35 = 98$ (par exemple $\binom{7}{2} = 21$, $\binom{7}{3} = \binom{7}{4} = 35$).

**Les masses possibles.** Si les sept poids choisis contiennent $23, 24, 25$ et $26$, on a déjà deux tas de même masse, car $26 + 23 = 25 + 24$. Sinon, la masse de quatre poids choisis est au plus $26 + 25 + 24 + 22 = 97$. Les masses de nos $98$ sous-ensembles sont alors des entiers compris entre $1$ et $97$ (trois poids ou moins pèsent au plus $26 + 25 + 24 = 75$).

**Tiroirs.** $98$ sous-ensembles et seulement $97$ masses possibles : deux sous-ensembles différents ont la même masse. Par le lemme, on peut former deux tas disjoints de même masse. 

**Conclusion.** Six poids peuvent convenir, mais jamais sept.
