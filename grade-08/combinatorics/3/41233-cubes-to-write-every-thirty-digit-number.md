---
id: "41233"
title: "Des cubes pour écrire tous les nombres de trente chiffres"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [chiffres, construction, minimum, denombrement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64511 ; Турнир городов, 30-й турнир (2008/2009), весенний тур, базовый вариант, 8–9 классы, задача 3"
  url: "https://problems.ru/view_problem_details_new.php?id=64511"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/64511.html"
---

## Statement

Lucas veut fabriquer des cubes, tous de la même taille, et écrire un chiffre sur chaque face de
chaque cube. Il veut pouvoir aligner certains de ces cubes pour écrire **n'importe quel** nombre de
$30$ chiffres. (Le $6$ et le $9$ ne peuvent pas s'échanger en retournant un cube.)

Quel est le plus petit nombre de cubes qui lui suffit ?

## Hints

1. Pour écrire $111\ldots1$ (trente chiffres $1$), combien de cubes différents doivent porter un $1$ ? Et pour le $0$, quel nombre de trente chiffres en demande le plus ?
2. Compte le nombre total de faces nécessaires : un même cube ne sert qu'une fois dans un nombre donné.
3. Pour la construction, écris la longue liste des chiffres à placer et distribue-les sur les cubes « en tournant », comme on distribue des cartes.

## Solution

**Il faut au moins $50$ cubes.** Pour écrire le nombre formé de trente chiffres $1$, il faut trente
cubes différents montrant un $1$ : au moins $30$ cubes portent un $1$. De même pour chacun des
chiffres $1, 2, \ldots, 9$. Pour le $0$, un nombre de trente chiffres ne commence pas par $0$, mais
$1000\ldots0$ contient $29$ zéros : au moins $29$ cubes portent un $0$.

Un cube qui porte deux fois le même chiffre ne compte qu'une fois dans le décompte ci-dessus. En
comptant, pour chaque cube, le nombre de chiffres différents qu'il porte, on trouve au total au moins

$$9 \times 30 + 29 = 299 .$$

Or chaque cube porte au plus $6$ chiffres différents. Avec $N$ cubes, $6N \geq 299$, donc
$N \geq 50$.

**$50$ cubes suffisent.** Écrivons la liste de $300$ chiffres formée de trente $1$, puis trente
$2$, …, puis trente $9$, puis trente $0$. Numérotons les cubes de $1$ à $50$ et distribuons la liste
dans l'ordre, en tournant : le $1^{\text{er}}$ chiffre sur le cube $1$, le $2^{\text{e}}$ sur le cube
$2$, …, le $50^{\text{e}}$ sur le cube $50$, le $51^{\text{e}}$ de nouveau sur le cube $1$, etc.
Chaque cube reçoit exactement $6$ chiffres.

Les trente copies d'un même chiffre occupent $30$ places consécutives de la liste, donc tombent sur
$30$ cubes différents (il faudrait au moins $51$ places consécutives pour revenir sur le même cube).
Ainsi chaque chiffre figure sur $30$ cubes différents, et aucun cube ne porte deux fois le même
chiffre.

Pour écrire un nombre de trente chiffres, on choisit les cubes position par position. Quand on
arrive à la position $j$ (de $1$ à $30$), où doit apparaître le chiffre $c$, au plus $j - 1 \leq 29$
cubes ont déjà été utilisés, alors que $30$ cubes portent $c$ : il en reste au moins un de libre, et
on le tourne pour montrer $c$.

**Le plus petit nombre de cubes est $50$.**
