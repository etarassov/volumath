---
id: "42228"
title: "Les chiffres de 1 à 9 en file, deux par deux multiples de 7 ou de 13"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [graphe, divisibilite, chiffres, construction, chemin-hamiltonien]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32994 ; Кружок Название ВМШ 57 школы класс Класс 8 год Год 1997/98 Место проведения 57 школа занятие Номер 9 Название Графы задача Номер 04"
  url: "https://problems.ru/view_problem_details_new.php?id=32994"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/32994.html"
---
## Statement

Écrire sur une ligne les chiffres de $1$ à $9$, chacun une seule fois, de sorte que deux chiffres consécutifs forment toujours un nombre à deux chiffres divisible par $7$ ou par $13$.

## Hints

1. Fais la liste de tous les nombres à deux chiffres, sans chiffre répété et sans zéro, qui sont divisibles par $7$ ou par $13$.
2. Regarde quels chiffres peuvent se trouver en dernière position d'un de ces nombres : il y en a un qui n'apparaît jamais comme second chiffre.
3. Ce chiffre commence donc la ligne. Poursuis pas à pas en regardant, à chaque étape, par quel chiffre on peut continuer.

## Solution

**La liste.** Les nombres à deux chiffres distincts et non nuls, divisibles par $7$ ou par $13$, sont :
$$13,\ 14,\ 21,\ 26,\ 28,\ 35,\ 39,\ 42,\ 49,\ 52,\ 56,\ 63,\ 65,\ 78,\ 84,\ 91,\ 98.$$
Chaque nombre dit qu'un chiffre peut être suivi d'un autre dans la ligne cherchée.

**Le chiffre $7$ ouvre la ligne.** Aucun de ces nombres ne se termine par $7$ : le chiffre $7$ ne peut suivre aucun chiffre, il est donc en première position. Le seul nombre qui commence par $7$ est $78$ : la ligne commence par $7, 8$. Le seul nombre qui commence par $8$ est $84$ : on continue par $4$.

**Après $7, 8, 4$.** Les nombres qui commencent par $4$ sont $42$ et $49$ : on continue par $2$ ou par $9$.

- *Si on continue par $2$.* Après $2$, on va vers $1$ ($21$) ou vers $6$ ($26$) ; $28$ est impossible car $8$ est déjà pris. Les chiffres restants sont $1, 3, 5, 6, 9$. On essaie les possibilités : $2, 1, 3$ puis $5$ ou $9$ ; ou $2, 6$ puis $3$ ou $5$. Chaque fois, la ligne se bloque avant d'avoir placé les neuf chiffres. Par exemple $\ldots, 2, 1, 3, 5, 6$ s'arrête (après $6$ on ne peut aller qu'en $3$ ou $5$, déjà pris) sans le $9$ ; et $\ldots, 2, 6, 3, 9, 1$ s'arrête sans le $5$. Aucune possibilité ne convient.
- *Si on continue par $9$.* Après $9$, on va vers $1$ ($91$) : $98$ est impossible, $8$ est pris. Après $1$, on va vers $3$ ($13$) : $14$ est impossible. Après $3$, on va vers $5$ ($35$) : $39$ est impossible. Après $5$, on va vers $2$ ($52$) ou vers $6$ ($56$). Avec $6$, la ligne s'arrête sans le $2$. Avec $2$, on termine par $6$ ($26$).

On trouve ainsi la ligne
$$7,\ 8,\ 4,\ 9,\ 1,\ 3,\ 5,\ 2,\ 6.$$
Vérification : $78 = 6 \times 13$, $84 = 12 \times 7$, $49 = 7 \times 7$, $91 = 7 \times 13$, $13$, $35 = 5 \times 7$, $52 = 4 \times 13$ et $26 = 2 \times 13$.

**Réponse.** Par exemple $784913526$ (et c'est la seule).
