---
id: "42023"
title: "Une route fermée : de 500 km à 1500 km"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [graphe, connexite, distance, disjonction-de-cas, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79307 ; « Квант », 1975, № 9, М343 ; Московская математическая олимпиада, 38-я (1975), 9 класс, 2 тур, задача 4, et 10 класс, 2 тур, задача 3 (Елисеев С.Л.)"
  url: "https://problems.ru/view_problem_details_new.php?id=79307"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/79307.html"
---

## Statement

Dans un pays, des villes sont reliées par des routes. Chaque route mesure moins de $500$ km, et de n'importe quelle ville on peut aller dans n'importe quelle autre en faisant **moins de $500$ km** par les routes (en prenant le plus court itinéraire).

Une route est fermée pour travaux, et on constate qu'on peut encore aller de n'importe quelle ville à n'importe quelle autre par les routes restantes. Montrer qu'on peut alors toujours le faire en parcourant **moins de $1500$ km**.

## Hints

1. Notez $AB$ la route fermée. Si le plus court itinéraire entre deux villes ne passe pas par $AB$, il reste valable : ces villes sont à moins de $500$ km.
2. Partagez les villes en deux groupes, selon que la fermeture de $AB$ allonge ou non la distance jusqu'à $A$.
3. Deux villes d'un même groupe sont à moins de $500$ km l'une de l'autre sans la route $AB$. Pour passer d'un groupe à l'autre, utilisez une route restante qui relie les deux groupes.

## Solution

On rappelle deux faits sur un plus court itinéraire (le plus court en kilomètres) : il ne passe jamais deux fois par la même route, et **chaque morceau d'un plus court itinéraire est lui-même un plus court itinéraire** entre ses extrémités.

Notons $AB$ la route fermée, de longueur $\ell$, et $d(X, Y)$ la distance la plus courte entre $X$ et $Y$ avec toutes les routes, et $d'(X, Y)$ la même quantité quand $AB$ est fermée. Par hypothèse, $d(X, Y) < 500$ et $d'(X, Y)$ est fini pour toutes les villes $X$, $Y$.

**Les deux groupes.** Soit $G_1$ l'ensemble des villes $X$ pour lesquelles fermer $AB$ n'allonge pas la distance à $A$ : $d'(X, A) = d(X, A)$. Il contient $A$. Soit $G_2$ l'ensemble des autres villes : pour elles, **tous** les plus courts itinéraires vers $A$ passent par $AB$.

**Deux villes d'un même groupe sont à moins de $500$ km, sans $AB$.** Soient $X$ et $Y$ dans le même groupe, et un plus court itinéraire $\mathcal{I}$ de $X$ à $Y$ (de longueur $d(X, Y) < 500$). S'il ne passe pas par $AB$, c'est fini. Sinon, il passe par $AB$ dans un sens ou dans l'autre.

- Si $\mathcal{I}$ est de la forme $X \cdots A\, B \cdots Y$ : le morceau $X \cdots A$ est un plus court itinéraire de $X$ à $A$ qui évite $AB$, donc $X \in G_1$, donc $Y \in G_1$ aussi. Alors il existe un plus court itinéraire de $Y$ à $A$ qui évite $AB$ ; en l'utilisant à la place de $B \cdots Y$ suivi de $AB$ (qui est lui aussi un plus court itinéraire de $Y$ à $A$), on obtient un itinéraire $X \cdots A \cdots Y$ de même longueur $d(X, Y)$, qui évite $AB$.
- Si $\mathcal{I}$ est de la forme $X \cdots B\, A \cdots Y$ : de même, le morceau $A \cdots Y$ est un plus court itinéraire qui évite $AB$, donc $Y \in G_1$, donc $X \in G_1$ ; on remplace $X \cdots B\, A$ par un plus court itinéraire de $X$ à $A$ qui évite $AB$, de même longueur.

Dans $G_2$ ni l'un ni l'autre cas n'arrive : le morceau trouvé placerait $X$ ou $Y$ dans $G_1$. Donc pour deux villes de $G_2$, les plus courts itinéraires évitent $AB$.

Dans tous les cas, deux villes d'un même groupe ont $d'(X, Y) < 500$.

**Passer d'un groupe à l'autre.** Si $G_2$ est vide, toutes les distances $d'$ sont inférieures à $500$ km : c'est fini. Sinon, comme le réseau sans $AB$ est connexe et que $G_1$ et $G_2$ sont tous deux non vides ($A \in G_1$), il existe une route $CD$ (différente de $AB$) qui relie une ville $C \in G_1$ à une ville $D \in G_2$. Pour $X \in G_1$ et $Y \in G_2$, on va de $X$ à $C$ (moins de $500$ km), puis par la route $CD$ (moins de $500$ km), puis de $D$ à $Y$ (moins de $500$ km), le tout sans $AB$. On parcourt moins de $1500$ km.

**Conclusion.** Quand $AB$ est fermée, on peut aller de n'importe quelle ville à n'importe quelle autre en faisant moins de $1500$ km.
