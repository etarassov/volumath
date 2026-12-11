---
id: "41645"
title: "La tour de Hanoï et deux variantes avec des déplacements interdits"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [recurrence, algorithme, minimum, puissances, hanoi]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60315 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 1, § 3, задачи 1.42, 1.43, 1.44. Réponses 255, 6 560 et 4 373 vérifiées par ordinateur (recherche exhaustive pour de petits n)"
  url: "https://problems.ru/view_problem_details_new.php?id=60315"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60315.html"
---

## Statement

Le jeu de la tour de Hanoï comporte trois piquets et huit disques de tailles toutes différentes, enfilés sur le premier piquet du plus grand (en bas) au plus petit (en haut). On doit déplacer toute la tour sur un autre piquet, en déplaçant un seul disque à chaque fois, sans jamais poser un disque sur un disque plus petit.

a) Montrer que le jeu a une solution. Quel est le plus petit nombre de déplacements nécessaires ?

b) Numérotons les piquets $1, 2, 3$ ; on déplace la tour du piquet $1$ au piquet $3$, mais il est interdit de déplacer directement un disque du piquet $1$ au piquet $3$, ou du piquet $3$ au piquet $1$ : tout passage se fait par le piquet $2$. Combien de déplacements faut-il au minimum ?

c) On revient aux règles du a) (on peut déplacer d'un piquet à n'importe quel autre), mais il est interdit de poser le plus petit disque sur le piquet $2$. Combien de déplacements faut-il, en déplaçant la tour du piquet $1$ au piquet $3$ ?

## Hints

1. Commencez avec $1$, $2$, $3$ disques et cherchez le nombre minimal de déplacements.
2. Pour déplacer le plus grand disque, que doit-on avoir fait avant ? Que faut-il faire après ?
3. Notez $K_n$ le minimum pour $n$ disques et trouvez une relation entre $K_{n+1}$ et $K_n$.
4. Dans b) et c), le plus grand disque doit être déplacé en deux étapes.

## Solution

**a)** Notons $K_n$ le nombre minimal de déplacements pour une tour de $n$ disques. Considérons une tour de $n + 1$ disques. Le plus grand disque, tout en bas, ne peut bouger que si les $n$ autres sont tous sur le troisième piquet, et le piquet d'arrivée est vide. Il faut donc :

1. déplacer la tour des $n$ petits disques sur le piquet libre : au moins $K_n$ déplacements ;
2. déplacer le plus grand disque : $1$ déplacement ;
3. replacer la tour des $n$ petits disques sur lui : $K_n$ déplacements.

Ces trois phases suffisent, et on ne peut pas faire moins. Donc $K_{n+1} = 2K_n + 1$, avec $K_1 = 1$. On en déduit $K_2 = 3$, $K_3 = 7$, $K_4 = 15$, et plus généralement $K_n + 1 = 2^n$ : en effet $K_{n+1} + 1 = 2(K_n + 1)$, donc $K_n + 1$ double à chaque disque supplémentaire.

Le jeu a donc toujours une solution, et pour $8$ disques :
**$K_8 = 2^8 - 1 = 255$ déplacements.**

**b)** Notons $L_n$ le minimum pour $n$ disques. On a $L_1 = 2$ (du piquet $1$ au $2$, puis du $2$ au $3$). Pour $n + 1$ disques, le plus grand disque doit aller du piquet $1$ au piquet $3$ en passant par le $2$ : au moment où il part du $1$, les $n$ autres sont sur le piquet $3$ ; pour qu'il arrive sur le $2$, ils ne sont pas sur le $2$, ils sont sur le $3$. Puis, pour qu'il aille du $2$ au $3$, il faut que le $3$ soit libre : les $n$ petits disques doivent être sur le piquet $1$. Donc :

1. tour de $n$ disques de $1$ à $3$ : $L_n$ ;
2. grand disque de $1$ à $2$ : $1$ ;
3. tour de $n$ disques de $3$ à $1$ : $L_n$ (même nombre, par symétrie) ;
4. grand disque de $2$ à $3$ : $1$ ;
5. tour de $n$ disques de $1$ à $3$ : $L_n$.

Donc $L_{n+1} = 3L_n + 2$, soit $L_{n+1} + 1 = 3(L_n + 1)$, et $L_n + 1 = 3 \times 3^{n-1} = 3^n$ (car $L_1 + 1 = 3$). Pour $8$ disques :
**$L_8 = 3^8 - 1 = 6\,560$ déplacements.**

**c)** Le plus petit disque ne peut jamais être sur le piquet $2$ ; donc dès que $n \geq 1$ disques plus petits que le grand disque sont à déplacer, ils ne peuvent pas tous être sur le piquet $2$. Le raisonnement de b) s'applique : le grand disque ne peut pas aller directement de $1$ à $3$ (il faudrait que tous les autres soient sur le piquet $2$, où le plus petit ne peut pas se trouver), il passe par le piquet $2$ et on retrouve la même relation $M_{n+1} = 3M_n + 2$. La seule différence est le départ : $M_1 = 1$ (un seul disque, qui va directement de $1$ à $3$). Donc $M_n + 1 = 3^{n-1}(M_1 + 1) = 2 \times 3^{n-1}$, et
**$M_8 = 2 \times 3^7 - 1 = 4\,373$ déplacements.**
