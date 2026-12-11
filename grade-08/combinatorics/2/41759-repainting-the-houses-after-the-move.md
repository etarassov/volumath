---
id: "41759"
title: "Repeindre les maisons après le déménagement"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [cycle, permutations, coloriage, parite]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 88217 ; Козлова Е. Г., «Сказки и подсказки», задача 285 ; Московская математическая олимпиада, XXXIII (1970), 7 класс, 1-й тур"
  url: "https://problems.ru/view_problem_details_new.php?id=88217"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/88217.html"
---

## Statement

Dans une petite ville, chaque famille habite sa propre maison. Un beau jour, toutes les familles déménagent : chacune s'installe dans une maison qu'occupait auparavant une autre famille.

On décide alors de repeindre toutes les maisons en rouge, en bleu ou en vert, de sorte que pour chaque famille, la couleur de sa nouvelle maison soit différente de celle de son ancienne maison.

Est-ce toujours possible ?

## Hints

1. Partez d'une famille, regardez dans quelle maison elle a emménagé, puis où est partie la famille qui habitait cette maison, et ainsi de suite. Que finit-on par obtenir ?
2. Les familles se répartissent en chaînes fermées. Une chaîne de longueur paire se peint facilement avec deux couleurs.
3. Et si la chaîne est de longueur impaire ? À quoi sert la troisième couleur ?

## Solution

**Les familles forment des cercles.** Partons d'une famille $F_1$. Elle a emménagé dans l'ancienne maison d'une famille $F_2$, qui a elle-même emménagé dans l'ancienne maison d'une famille $F_3$, et ainsi de suite. Comme il n'y a qu'un nombre fini de familles et que chaque maison a reçu exactement une famille, on finit par revenir à $F_1$. On obtient une chaîne fermée $F_1 \to F_2 \to \cdots \to F_k \to F_1$, avec $k \geqslant 2$ puisque personne n'est resté chez soi. Les maisons de cette chaîne ne concernent que ces familles.

En recommençant avec une famille qui n'est pas encore dans une chaîne, on range toutes les familles dans des chaînes séparées. On peut peindre chaque chaîne indépendamment des autres.

Dans une chaîne, notons $M_i$ l'ancienne maison de $F_i$ : la famille $F_i$ passe de la maison $M_i$ à la maison $M_{i+1}$ (et $F_k$ passe de $M_k$ à $M_1$). Il faut que deux maisons voisines dans la liste circulaire $M_1, M_2, \ldots, M_k, M_1$ aient des couleurs différentes.

**Chaîne de longueur paire.** On peint $M_1, M_2, \ldots, M_k$ alternativement en bleu et en vert. Comme $k$ est pair, $M_k$ est verte et $M_1$ bleue : deux maisons voisines ont toujours des couleurs différentes.

**Chaîne de longueur impaire.** On peint $M_1$ en rouge, puis $M_2, \ldots, M_k$ alternativement en bleu et en vert. Il y a $k - 1$ maisons alternées, un nombre pair : $M_2$ est bleue, $M_k$ est verte. Deux voisines parmi $M_2, \ldots, M_k$ sont de couleurs différentes, et $M_1$, seule maison rouge, diffère de $M_2$ et de $M_k$.

**Réponse : oui, c'est toujours possible.**

## Going further

Deux couleurs ne suffisent pas toujours : avec trois familles qui tournent ($F_1$ chez $F_2$, $F_2$ chez $F_3$, $F_3$ chez $F_1$), les trois maisons devraient être deux à deux de couleurs différentes.
