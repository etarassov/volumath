---
id: "41257"
title: "Des files de soldats en zigzag"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, disjonction-de-cas, permutations, ordre]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32132 ; Турнир им. Ломоносова, 1991 (14-й турнир), задача 8"
  url: "https://problems.ru/view_problem_details_new.php?id=32132"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/32132.html"
---

## Statement

Une file de soldats est dite **irrégulière** si, parmi trois soldats consécutifs, jamais leurs tailles
ne vont en croissant ni en décroissant (on ne trouve jamais « petit, moyen, grand », ni « grand,
moyen, petit »). Combien de files irrégulières peut-on former avec

1. quatre soldats de tailles toutes différentes ;
2. cinq soldats de tailles toutes différentes ?

## Hints

1. Pour chaque couple de voisins, note $<$ si le soldat de droite est plus grand que celui de gauche, et $>$ sinon. Que doit-on lire dans une file irrégulière ?
2. Les signes alternent donc : $<, >, <, >, \ldots$ ou $>, <, >, <, \ldots$ Les deux types ont-ils le même nombre de files ?
3. Dans une file du type $< > < \ldots$, où peut se trouver le plus grand des soldats ? Une fois sa place fixée, que reste-t-il à compter ?

## Solution

Notons les soldats par leur rang de taille : $1$ le plus petit, $2$, $3$, … jusqu'au plus grand.
Entre deux voisins, écrivons $<$ ou $>$. Dire que trois voisins ne sont jamais rangés par taille
croissante ou décroissante signifie que deux signes consécutifs sont toujours différents : les signes
**alternent**. Il y a deux types de files : $< > < > \cdots$ et $> < > < \cdots$. En remplaçant
chaque taille $t$ par $n + 1 - t$ (le plus grand devient le plus petit), les deux types s'échangent :
ils ont **autant** de files l'un que l'autre. Comptons donc le premier type et doublons.

**1. Quatre soldats, type $a < b > c < d$.** Le soldat $4$ est plus grand que ses voisins, donc il est
en position $b$ ou en position $d$.

- $d = 4$ : alors $a < b > c$ avec $a, b, c \in \{1, 2, 3\}$. Le plus grand des trois est au milieu : $b = 3$, et $a, c$ sont $1, 2$ dans un ordre quelconque : $2$ files.
- $b = 4$ : alors $c < d$. On choisit $a$ parmi $1, 2, 3$ (3 façons), les deux autres sont dans l'ordre croissant : $3$ files.

Cela fait $5$ files de ce type, donc $2 \times 5 = 10$ files irrégulières.

**2. Cinq soldats, type $a < b > c < d > e$.** Le soldat $5$ est en position $b$ ou $d$.

- $b = 5$ : $a$ est l'un des quatre autres soldats (4 façons), et les trois restants forment $c < d > e$, ce qui laisse $2$ façons (le plus grand au milieu). Total : $4 \times 2 = 8$.
- $d = 5$ : par symétrie de la file, aussi $8$ files.

Cela fait $16$ files de ce type, donc $2 \times 16 = 32$ files irrégulières.

**Réponses : $10$ files avec quatre soldats, $32$ avec cinq.**
