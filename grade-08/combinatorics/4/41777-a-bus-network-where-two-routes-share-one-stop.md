---
id: "41777"
title: "Un réseau de bus où deux lignes se croisent exactement une fois"
grade: 8
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [double-comptage, graphe, denombrement, construction]
adapted_from: null
see_also: ["41778", "42310", "42326"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 76531 ; Московская математическая олимпиада, 1946 (9-я), 7-8 классы, 2-й тур, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=76531"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/76531.html"
---

## Statement

Le réseau de bus d'une ville est organisé ainsi :

1. de n'importe quel arrêt on peut aller à n'importe quel autre arrêt **sans changer de ligne** ;
2. pour deux lignes quelconques, il y a **un seul** arrêt où on peut passer de l'une à l'autre ;
3. chaque ligne a **exactement trois arrêts**.

Combien y a-t-il de lignes dans cette ville ? (On sait qu'il y en a plus d'une.)

## Hints

1. Fixez une ligne $a$ et un arrêt $B$ qui n'est pas sur $a$. Chaque ligne passant par $B$ coupe $a$ : combien de lignes passent par $B$ ?
2. Combien d'arrêts y a-t-il en tout ?
3. Comptez les paires d'arrêts. Combien de paires par ligne ? Combien de lignes passent par une paire d'arrêts donnée ?

## Solution

**Le nombre d'arrêts.** Soit $a$ une ligne. Il y a un arrêt $B$ hors de $a$ (sinon, tous les arrêts seraient les trois arrêts de $a$, et toute autre ligne, avec ses trois arrêts, aurait trois arrêts communs avec $a$, ce qui contredit 2).

Toute ligne passant par $B$ coupe $a$ en un arrêt (condition 2), et deux lignes distinctes passant par $B$ coupent $a$ en des arrêts **différents** (sinon elles auraient deux arrêts communs : $B$ et cet arrêt). De plus, pour chacun des trois arrêts de $a$, il y a une ligne qui le relie à $B$ (condition 1). Donc il y a exactement $3$ lignes passant par $B$.

Chacune a, outre $B$, deux autres arrêts, et ces $3 \times 2 = 6$ arrêts sont différents (deux de ces lignes n'ont en commun que $B$). Tout arrêt est relié à $B$ par une ligne (condition 1), donc il y a exactement $1 + 6 = 7$ arrêts.

**Le nombre de lignes.** Il y a $\binom{7}{2} = 21$ paires d'arrêts. Chaque paire d'arrêts est sur une ligne (condition 1), et sur une seule (si deux lignes avaient deux arrêts communs, elles se croiseraient deux fois). Une ligne a trois arrêts, donc $3$ paires. On a $21 / 3 = 7$ lignes.

**Ce réseau existe.** Numérotons les arrêts de $1$ à $7$ et prenons les lignes $\{1,2,4\}$, $\{2,3,5\}$, $\{3,4,6\}$, $\{4,5,7\}$, $\{5,6,1\}$, $\{6,7,2\}$, $\{7,1,3\}$. On vérifie que deux lignes quelconques ont exactement un arrêt commun, et que toute paire d'arrêts est dans une ligne.

**Réponse : $7$ lignes.**
