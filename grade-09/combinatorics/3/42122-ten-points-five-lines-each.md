---
id: "42122"
title: "Dix points, cinq lignes par point"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, graphe-planaire, formule-euler, degre, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["42121"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30802 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 24"
  url: "https://problems.ru/view_problem_details_new.php?id=30802"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30802.html"
---

## Statement

On place dix points dans le plan, et on les relie par des lignes de façon que de chaque point partent exactement cinq lignes, deux points étant reliés par au plus une ligne.

Montrer qu'on ne peut pas faire ce dessin sans que deux lignes se croisent.

On admet la **formule d'Euler** : pour un dessin du plan d'un seul tenant, formé de $S$ points reliés par $A$ lignes qui ne se coupent pas (sauf en leurs extrémités), et qui découpe le plan en $F$ régions, **la région extérieure comprise**,

$$S - A + F = 2 .$$

## Hints

1. Combien de lignes y a-t-il ? (Chaque ligne a deux bouts.)
2. Le dessin est-il d'un seul tenant ? Combien de points faut-il au minimum pour qu'un morceau ait cinq lignes en chaque point ?
3. Utilisez la formule d'Euler, puis comptez les côtés des régions comme dans l'exercice « Cinq points reliés deux à deux ».

## Solution

Il y a $\dfrac{10 \times 5}{2} = 25$ lignes. Supposons qu'on puisse les dessiner sans croisement.

**Le dessin est d'un seul tenant.** Dans un morceau du dessin, chaque point a $5$ voisins différents, donc le morceau a au moins $6$ points. Deux morceaux séparés demanderaient au moins $12$ points, mais il n'y en a que $10$. Il y a donc un seul morceau.

**Formule d'Euler.** $10 - 25 + F = 2$, donc $F = 17$ régions.

**Comptons les côtés.** Chaque région est bordée par au moins $3$ lignes (il n'y a ni ligne qui boucle, ni deux lignes entre les deux mêmes points), donc le total des côtés des régions est au moins $3 \times 17 = 51$. Mais chaque ligne borde deux régions, donc ce total vaut exactement $2 \times 25 = 50$. Or $50 < 51$ : contradiction.

**On ne peut pas dessiner cette figure sans croisement.**
