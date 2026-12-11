---
id: "41917"
title: "Numéroter les arêtes du cube, avec un numéro de trop"
grade: 8
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, double-comptage, parite, construction, cube]
adapted_from: null
see_also: ["0713", "41827"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73677 ; журнал «Квант», 1972, № 5, задача М142 (авторы Константинов Н.Н., Васильев Н.Б.) ; la partie a) est la même que celle de l'exercice 0713, la partie b) est nouvelle ; l'exemple a été trouvé par recherche exhaustive"
  url: "https://problems.ru/view_problem_details_new.php?id=73677"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/73677.html"
---

## Statement

Un cube a $8$ sommets et $12$ arêtes, et trois arêtes aboutissent à chaque sommet.

![Le cube et ses huit sommets](41917-figure-1.svg)

a) Montrer qu'on ne peut pas numéroter les arêtes du cube avec les nombres $1, 2, \ldots, 12$ (un nombre par arête, chacun une seule fois) de façon que, pour chaque sommet, la somme des numéros des trois arêtes qui y aboutissent soit toujours la même.

b) Peut-on rayer **un** des nombres $1, 2, \ldots, 13$ et numéroter les arêtes avec les douze nombres restants, un nombre par arête, de façon que la somme soit la même en chacun des huit sommets ?

## Hints

1. Pour la question a, appelle $s$ la somme commune aux huit sommets, et additionne les huit sommes. Combien de fois chaque numéro est-il compté ?
2. Calcule $1 + 2 + \cdots + 12$ et vois si $8s$ peut être égal au double de ce total.
3. Pour la question b, fais le même calcul avec les nombres de $1$ à $13$ privés d'un nombre $r$. Quelles valeurs de $r$ sont possibles ?
4. Essaie $r = 7$ : la somme commune doit alors être $21$. Commence par placer les plus grands nombres, $13$, $12$, $11$, sur des arêtes qui ne se touchent pas.

## Solution

**a)** Supposons qu'une telle numérotation existe, et notons $s$ la somme commune aux huit sommets. Additionnons les huit sommes : on obtient $8s$. Mais dans cette somme, chaque arête est comptée **deux fois**, une fois à chacune de ses extrémités. Donc
$$8s = 2 \times (1 + 2 + \cdots + 12) = 2 \times 78 = 156.$$
Ainsi $s = \frac{156}{8} = \text{19,5}$. Or $s$ est une somme de trois entiers, donc un entier. C'est une contradiction : c'est impossible.

**b)** Oui, c'est possible. Notons $r$ le nombre rayé. Le même calcul donne
$$8s = 2 \times (91 - r), \quad \text{donc} \quad 4s = 91 - r.$$
Il faut que $91 - r$ soit un multiple de $4$ : $r$ vaut $3$, $7$ ou $11$. Prenons $r = 7$ : alors $s = 21$.

Nommons les sommets $A, B, C, D$ (face du bas) et $E, F, G, H$ (face du haut, $E$ au-dessus de $A$, $F$ au-dessus de $B$, et ainsi de suite). Voici une numérotation des arêtes avec les nombres de $1$ à $13$ privés de $7$ :

| Arête | $AB$ | $AD$ | $AE$ | $BC$ | $BF$ | $DC$ | $DH$ | $CG$ | $EF$ | $EH$ | $FG$ | $HG$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Numéro | $1$ | $8$ | $12$ | $9$ | $11$ | $10$ | $3$ | $2$ | $4$ | $5$ | $6$ | $13$ |

![Les numéros sur les arêtes](41917-figure-2.svg)

Vérifions sommet par sommet :

- en $A$ : $1 + 8 + 12 = 21$ ;
- en $B$ : $1 + 9 + 11 = 21$ ;
- en $C$ : $9 + 10 + 2 = 21$ ;
- en $D$ : $8 + 10 + 3 = 21$ ;
- en $E$ : $12 + 4 + 5 = 21$ ;
- en $F$ : $11 + 4 + 6 = 21$ ;
- en $G$ : $2 + 6 + 13 = 21$ ;
- en $H$ : $3 + 5 + 13 = 21$.

Les douze numéros utilisés sont bien $1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13$, chacun une fois.

**Conclusion.** Avec les nombres de $1$ à $12$, c'est impossible ; en rayant $7$ parmi $1, \ldots, 13$, c'est possible.

## Going further

Dans la question b, on a trouvé trois valeurs possibles pour $r$ : $3$, $7$ et $11$, avec pour somme commune $22$, $21$ ou $20$. Il existe une numérotation dans chacun de ces trois cas. Pour le montrer à partir de celle de $r = 7$ ou pour passer de $r = 3$ à $r = 11$, que devient une numérotation si l'on remplace chaque numéro $n$ par $14 - n$ ?
