---
id: "42238"
title: "Cent juges et un classement qui plaît à la moitié d'entre eux"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 45
tags: [graphe-oriente, relation, transitivite, recurrence, classement]
adapted_from: null
see_also: ["2814"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65244 ; олимпиада Название Всероссийская олимпиада по математике год Вариант 2014/2015 этап Вариант 4 класс Класс 10 задача Номер 10.3"
  url: "https://problems.ru/view_problem_details_new.php?id=65244"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65244.html"
---
## Statement

Lors d'un concours de vélo artistique, $100$ juges ont chacun classé tous les participants, du meilleur au moins bon selon lui. On constate qu'il n'existe **jamais** trois participants $A$, $B$, $C$ et trois juges dont :

- le premier trouve que $A$ est le meilleur des trois et $B$ le moins bon,
- le deuxième trouve que $B$ est le meilleur et $C$ le moins bon,
- le troisième trouve que $C$ est le meilleur et $A$ le moins bon.

Montrer qu'on peut établir un classement général de tous les participants tel que, pour deux participants quelconques $A$ et $B$, celui qui est placé plus haut soit jugé meilleur que l'autre par **au moins la moitié** des juges.

## Hints

1. Pour deux participants $A$ et $B$, écris $A \to B$ si au moins $51$ juges préfèrent $A$ à $B$. Peut-on avoir à la fois $A \to B$ et $B \to A$ ?
2. Montre que si $A \to B$ et $B \to C$, alors $A \to C$. Suppose le contraire et utilise l'interdiction de l'énoncé : cherche trois juges bien choisis.
3. Ensuite il s'agit de ranger tous les participants de façon que chaque $A \to B$ place $A$ au-dessus de $B$. Retire un participant qui n'est « devant » personne, et recommence.

## Solution

Pour deux participants $A$ et $B$, écrivons $A \to B$ si au moins $51$ juges préfèrent $A$ à $B$. On ne peut pas avoir à la fois $A \to B$ et $B \to A$, car $51 + 51 > 100$. Si on n'a ni $A \to B$ ni $B \to A$, chacun est préféré par exactement $50$ juges.

**Transitivité : si $A \to B$ et $B \to C$, alors $A \to C$.** Supposons le contraire : au plus $50$ juges préfèrent $A$ à $C$, donc au moins $50$ préfèrent $C$ à $A$.

- Au moins $51$ juges préfèrent $A$ à $B$ ; au moins $50$ préfèrent $C$ à $A$. Comme $51 + 50 > 100$, un juge $J_1$ pense $C > A > B$ : pour lui $C$ est le meilleur des trois et $B$ le moins bon.
- Au moins $51$ juges préfèrent $B$ à $C$ ; au moins $50$ préfèrent $C$ à $A$. Comme $51 + 50 > 100$, un juge $J_2$ pense $B > C > A$ : $B$ est le meilleur, $A$ le moins bon.
- Au moins $51$ juges préfèrent $A$ à $B$ et au moins $51$ préfèrent $B$ à $C$ ; comme $51 + 51 > 100$, un juge $J_3$ pense $A > B > C$ : $A$ est le meilleur, $C$ le moins bon.

Les trois juges $J_1$ ($C$ meilleur, $B$ moins bon), $J_2$ ($B$ meilleur, $A$ moins bon), $J_3$ ($A$ meilleur, $C$ moins bon) réalisent exactement la situation interdite par l'énoncé, en renommant les trois participants. C'est une contradiction, donc $A \to C$.

**Il n'y a pas de cycle.** Supposons un cycle $A_1 \to A_2 \to \cdots \to A_k \to A_1$ avec $k \ge 2$ (on prend le plus court). Si $k \ge 3$, la transitivité donne $A_1 \to A_3$, ce qui raccourcit le cycle : $A_1 \to A_3 \to \cdots \to A_k \to A_1$. On arrive ainsi à un cycle de longueur $2$ : $A \to B$ et $B \to A$, ce qui est impossible.

**Le classement.** On range les participants en partant de la fin. Il existe un participant $P$ d'où ne part aucune flèche : sinon, en suivant les flèches à partir de n'importe quel participant, on finirait par retomber sur un participant déjà rencontré, donc on aurait un cycle. On place $P$ en dernier, on le retire, et on recommence avec les participants restants (les flèches entre eux n'ont pas changé, et il n'y a toujours pas de cycle).

On obtient un classement où chaque flèche $A \to B$ va d'un participant placé plus haut vers un participant placé plus bas. Soient deux participants quelconques, $A$ placé plus haut que $B$. On n'a pas $B \to A$, donc au plus $50$ juges préfèrent $B$ à $A$ : au moins $50$ préfèrent $A$ à $B$, soit au moins la moitié.

**Conclusion.** Le classement ainsi construit répond à la question.
