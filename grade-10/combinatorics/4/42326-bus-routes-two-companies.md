---
id: "42326"
title: "Deux compagnies d'arrêts pour un réseau de bus"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, coloriage, construction, disjonction-de-cas]
adapted_from: null
see_also: ["41777"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116762 ; Всероссийская олимпиада по математике, 2011-2012, 9 класс, задача 9.8 (Автор: Дольников В.Л.)"
  url: "https://problems.ru/view_problem_details_new.php?id=116762"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/116762.html"
---

## Statement

Le réseau de bus d'une ville est organisé ainsi : deux lignes quelconques ont **exactement un arrêt commun**, et chaque ligne compte **au moins $4$ arrêts**.

Montrer qu'on peut répartir tous les arrêts entre deux compagnies de façon que sur **chaque ligne** il y ait à la fois des arrêts de la première compagnie et des arrêts de la seconde.

## Hints

1. Si un arrêt est sur toutes les lignes, c'est très simple. Sinon, cherchez trois lignes qui ne passent pas toutes par un même arrêt.
2. Pour trois lignes $l_1, l_2, l_3$ qui ne se coupent pas toutes en un arrêt, nommez leurs trois arrêts communs deux à deux. Donnez-les à la seconde compagnie.
3. Donnez à la première compagnie tous les autres arrêts de $l_1$, $l_2$, $l_3$ ; toutes les lignes ayant au moins $4$ arrêts, que peut-on dire d'une quatrième ligne $l$ ?

## Solution

**Cas simple : un arrêt $A$ est sur toutes les lignes.** On donne $A$ à la première compagnie et tous les autres arrêts à la seconde. Chaque ligne passe par $A$ et possède au moins $3$ autres arrêts : elle a des arrêts des deux compagnies.

**Cas général.** Prenons deux lignes $l_1, l_2$ dont l'arrêt commun est $A$. Comme aucun arrêt n'est sur toutes les lignes, il existe une ligne $l_3$ qui ne passe pas par $A$. Notons $B$ l'arrêt commun de $l_1$ et $l_3$, et $C$ celui de $l_2$ et $l_3$. Les trois arrêts $A, B, C$ sont différents (par exemple $B \neq A$ car $A \notin l_3$, et $B \neq C$ sinon $B$ serait un arrêt commun de $l_1$ et $l_2$ autre que $A$). Aucun de ces arrêts n'est sur les trois lignes à la fois.

**Répartition.**

- La **première compagnie** reçoit tous les arrêts de $l_1$, $l_2$, $l_3$ autres que $A, B, C$.
- La **seconde compagnie** reçoit tous les autres arrêts, y compris $A, B, C$.

**Les lignes $l_1, l_2, l_3$.** La ligne $l_1$ passe par $A$ et $B$ (seconde compagnie) et, ayant au moins $4$ arrêts, par au moins deux autres arrêts, qui ne sont pas $C$ (car $C \in l_1$ ferait de $C$ un deuxième arrêt commun de $l_1$ et $l_2$) : ce sont des arrêts de la première compagnie. Même raisonnement pour $l_2$ (arrêts $A, C$) et $l_3$ (arrêts $B, C$). Ces trois lignes ont donc des arrêts des deux compagnies.

**Une autre ligne $l$.**

- *Il y a un arrêt de la seconde compagnie sur $l$.* Les arrêts de la première compagnie qui sont sur $l$ sont parmi les arrêts de $l_1 \cup l_2 \cup l_3$, et $l$ n'a qu'un seul arrêt commun avec chacune de ces trois lignes : elle a au plus $3$ arrêts de la première compagnie. Comme elle a au moins $4$ arrêts, l'un au moins est de la seconde.
- *Il y a un arrêt de la première compagnie sur $l$.* Soient $X_1, X_2, X_3$ les arrêts communs de $l$ avec $l_1, l_2, l_3$. La ligne $l$ ne passe pas par deux des arrêts $A, B, C$ : par exemple si elle passait par $A$ et $B$, elle aurait deux arrêts communs avec $l_1$. Supposons que $X_1, X_2, X_3$ soient tous parmi $A, B, C$ : $X_1 \in \{A, B\}$ (car $X_1 \in l_1$), $X_2 \in \{A, C\}$, $X_3 \in \{B, C\}$. Mais alors, si $X_1 = A$, on a soit $X_2 = A$ et alors $X_3 \in \{B, C\}$ donne un second arrêt de $\{A, B, C\}$ sur $l$, soit $X_2 = C$ et $l$ passe par $A$ et $C$ ; si $X_1 = B$, alors $X_2 \in \{A, C\}$ donne encore deux arrêts de $\{A, B, C\}$ sur $l$. Dans tous les cas $l$ passerait par deux des trois arrêts, ce qui est exclu. L'un au moins des $X_i$ est donc en dehors de $\{A, B, C\}$, et c'est un arrêt de la première compagnie.

Sur chaque ligne, il y a des arrêts des deux compagnies. $\blacksquare$
