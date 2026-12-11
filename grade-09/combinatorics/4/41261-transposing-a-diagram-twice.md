---
id: "41261"
title: "Retourner deux fois le tableau"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [diagramme-de-young, involution, demonstration, double-comptage]
adapted_from: null
see_also: ["41260", "41262"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98424 ; Турнир городов, 1998/1999 (20-й турнир, весенний тур, тренировочный вариант, 8-9 классы), задача 3 ; la même construction est celle de la задача 61510, non importée"
  url: "https://problems.ru/view_problem_details_new.php?id=98424"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98424.html"
---

## Statement

Sur un premier tableau, on a écrit plusieurs entiers strictement positifs. On écrit sur un deuxième
tableau les nombres suivants : $b_0$ est le nombre d'entiers écrits sur le premier tableau, $b_1$ est
le nombre d'entiers **strictement supérieurs à $1$**, $b_2$ le nombre d'entiers **strictement
supérieurs à $2$**, et ainsi de suite, tant que l'on obtient des nombres strictement positifs
(on n'écrit pas de zéros).

Sur un troisième tableau, on écrit, à partir des nombres du deuxième, les nombres $c_0, c_1, c_2,
\ldots$ obtenus **par la même règle** appliquée aux nombres du deuxième tableau.

Montrer que les nombres écrits sur le premier et sur le troisième tableau sont les mêmes (à l'ordre
près).

Par exemple, si le premier tableau porte $5, 3, 3, 2$, le deuxième porte $4, 4, 3, 1, 1$, et le
troisième porte de nouveau $5, 3, 3, 2$.

## Hints

1. Trie les nombres du premier tableau du plus grand au plus petit et représente chacun par une rangée de cases alignées à gauche. Que sont alors les nombres $b_0, b_1, \ldots$ ?
2. Compare $b_k$ à la longueur d'une colonne du dessin.
3. Que fait la règle appliquée une deuxième fois au dessin ?

## Solution

Rangeons les nombres du premier tableau du plus grand au plus petit, et dessinons-les comme des
rangées de cases alignées à gauche : un nombre $a$ devient une rangée de $a$ cases.

Pour $5, 3, 3, 2$ :

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $5$ | ■ | ■ | ■ | ■ | ■ |
| $3$ | ■ | ■ | ■ | | |
| $3$ | ■ | ■ | ■ | | |
| $2$ | ■ | ■ | | | |

**Que sont les $b_k$ ?** Le nombre $b_k$ est le nombre d'entiers du premier tableau strictement
supérieurs à $k$, c'est-à-dire le nombre de rangées qui ont **au moins $k + 1$ cases**. Or une
rangée a une case dans la colonne $k + 1$ si et seulement si elle a au moins $k + 1$ cases. Donc
$b_k$ est le nombre de cases de la **colonne** numéro $k + 1$. Dans l'exemple : colonnes de
longueurs $4, 4, 3, 1, 1$.

Le deuxième tableau porte donc les longueurs des colonnes du dessin, de gauche à droite, chacune
supérieure ou égale à celle qui la suit (une colonne est au plus aussi longue que la précédente,
puisque les rangées sont alignées à gauche).

**Que fait la règle une deuxième fois ?** Dessinons les nombres du deuxième tableau comme des
rangées alignées à gauche : on obtient le dessin du premier tableau **retourné** (les colonnes sont
devenues des rangées, comme si l'on avait échangé lignes et colonnes). Appliquer la règle à ce
dessin revient, d'après ce qui précède, à lire les longueurs de ses colonnes. Or les colonnes de
ce dessin retourné sont les rangées du dessin de départ.

Le troisième tableau porte donc les longueurs des rangées du dessin de départ, c'est-à-dire les nombres du
premier tableau, rangés du plus grand au plus petit.

**Les deux tableaux portent bien les mêmes nombres.**
