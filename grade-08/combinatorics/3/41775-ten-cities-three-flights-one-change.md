---
id: "41775"
title: "Au plus trois vols par ville et une seule correspondance"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, maximum, majoration, construction, denombrement]
adapted_from: null
see_also: ["41776", "42319", "41915"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116441 ; Московская математическая регата, 2011/12, 11 класс, 1-й тур, задача 11.4.3"
  url: "https://problems.ru/view_problem_details_new.php?id=116441"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/116441.html"
---

## Statement

Dans un pays, le réseau aérien est tel que chaque ville est reliée par des vols directs à **au plus trois** autres villes, et que, depuis n'importe quelle ville, on peut rejoindre n'importe quelle autre ville en faisant **au plus une correspondance** (c'est-à-dire avec au plus deux vols).

Quel est le plus grand nombre de villes que ce pays peut avoir ?

## Hints

1. Fixez une ville $A$. Combien de villes peut-on atteindre depuis $A$ avec un seul vol ?
2. Chacune de ces villes est reliée à $A$ et au plus à deux autres. Combien de villes peut-on atteindre en deux vols ?
3. Pour la construction, prenez un pentagone extérieur, un pentagone étoilé à l'intérieur, et reliez chaque sommet extérieur au sommet intérieur qui lui correspond.

## Solution

**Il y a au plus $10$ villes.** Fixons une ville $A$ du pays. Depuis $A$, on atteint en un vol au plus $3$ villes. Chacune de ces trois villes a, outre $A$, au plus $2$ autres liaisons, donc on atteint au plus $3 \times 2 = 6$ villes avec une correspondance. En tout, $A$ plus au plus $3$ plus au plus $6$ : au plus $1 + 3 + 6 = 10$ villes.

**Il existe un réseau de $10$ villes.** Appelons les villes $A_1, \ldots, A_5$ et $B_1, \ldots, B_5$ (les indices sont lus modulo $5$). Les vols directs sont :

- $A_i$ avec $A_{i+1}$ (cinq vols, qui forment un pentagone) ;
- $B_i$ avec $B_{i+2}$ (cinq vols, qui forment une étoile à cinq branches) ;
- $A_i$ avec $B_i$ (cinq vols).

Chaque ville a exactement $3$ vols directs. Il reste à voir qu'on peut aller de n'importe quelle ville à n'importe quelle autre avec au plus deux vols. Par exemple, depuis $A_1$ : les vols directs mènent à $A_2$, $A_5$ et $B_1$ ; avec une correspondance on atteint $A_3$ (par $A_2$), $B_2$ (par $A_2$), $A_4$ (par $A_5$), $B_5$ (par $A_5$), $B_3$ et $B_4$ (par $B_1$) : ce sont bien les $6$ autres villes. Le réseau est invariant par la rotation d'un cinquième de tour qui envoie $A_i$ sur $A_{i+1}$ et $B_i$ sur $B_{i+1}$ (et on vérifie de la même façon à partir de $B_1$ : par $B_3$ on atteint $A_3$ et $B_5$, par $B_4$ on atteint $A_4$ et $B_2$, par $A_1$ on atteint $A_2$ et $A_5$), donc le cas de $A_1$ suffit pour toutes les villes $A_i$, et celui de $B_1$ pour toutes les villes $B_i$.

**Réponse : $10$ villes.**
