---
id: "41647"
title: "Une grenouille saute de sommet en sommet d'un triangle"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, recurrence, chemins, graphe, suites]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61473 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 11, § 2, задача 11.046. Formule vérifiée par ordinateur pour n de 0 à 7"
  url: "https://problems.ru/view_problem_details_new.php?id=61473"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61473.html"
---

## Statement

Une grenouille saute sur les sommets d'un triangle $ABC$ : à chaque saut, elle va dans l'un des deux autres sommets.

De combien de façons peut-elle aller de $A$ à $A$ en exactement $n$ sauts ?

(Par exemple, pour $n = 2$ il y a $2$ façons : $A \to B \to A$ et $A \to C \to A$.)

## Hints

1. Calculez le nombre de façons pour $n = 0, 1, 2, 3, 4$.
2. Notez $a_n$ le nombre de chemins de longueur $n$ de $A$ à $A$, et $b_n$ ceux de $A$ à $B$. Que vaut $b_n$ pour $C$ ?
3. Écrivez $a_{n+1}$ et $b_{n+1}$ en fonction de $a_n$ et $b_n$.
4. Combien de chemins de longueur $n$ en tout, depuis $A$ ?

## Solution

Notons $a_n$ le nombre de chemins de $n$ sauts qui partent de $A$ et finissent en $A$, et $b_n$ le nombre de ceux qui finissent en $B$. Par symétrie entre $B$ et $C$, il y en a aussi $b_n$ qui finissent en $C$.

**Relations.** Pour finir en $A$ après $n + 1$ sauts, il faut être en $B$ ou $C$ après $n$ sauts, puis sauter vers $A$ : $a_{n+1} = 2 b_n$. Pour finir en $B$, il faut être en $A$ ou en $C$ : $b_{n+1} = a_n + b_n$.

**Une différence qui se simplifie.** Posons $d_n = a_n - b_n$. Alors
$$d_{n+1} = 2 b_n - (a_n + b_n) = b_n - a_n = -d_n .$$
Comme $d_0 = a_0 - b_0 = 1 - 0 = 1$, on a $d_n = (-1)^n$.

**Une somme qui est connue.** À chaque saut, la grenouille a $2$ choix, donc il y a $2^n$ chemins de longueur $n$ au total, et ils finissent en $A$, $B$ ou $C$ : $a_n + 2b_n = 2^n$.

**Conclusion.** On a $a_n + 2b_n = 2^n$ et $a_n - b_n = (-1)^n$. En ajoutant la première égalité au double de la seconde, les $b_n$ disparaissent :
$$3 a_n = (a_n + 2b_n) + 2(a_n - b_n) = 2^n + 2(-1)^n .$$

**Le nombre de chemins est $a_n = \dfrac{2^n + 2(-1)^n}{3}$.**

Vérification : $n = 0, 1, 2, 3, 4, 5$ donnent $1, 0, 2, 2, 6, 10$.
