---
id: "42131"
title: "Le chevalier du pays de Mara"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [graphe, periodicite, tiroirs, raisonnement-par-l-absurde, cycle]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78825 ; Московская математическая олимпиада, 35-я, 1972, 7 класс, 2 тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=78825"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/78825.html"
---

## Statement

Dans le pays de Mara, il y a plusieurs châteaux, reliés par des routes, et de chaque château partent exactement trois routes. Un chevalier quitte un château et se promène sur les routes. À chaque château où il arrive, il tourne **à droite ou à gauche** par rapport à la route sur laquelle il est arrivé (il prend l'une des deux autres routes).

Il ne tourne **jamais deux fois de suite du même côté** : s'il vient de tourner à droite, il tournera à gauche au château suivant, et inversement. (Son tout premier virage est libre.)

Montrer qu'il finira par revenir à son château de départ.

## Hints

1. Il n'y a qu'un nombre fini de routes. Combien de « situations » différentes (une route parcourue dans un certain sens, et le côté du dernier virage) peut-il y avoir ?
2. Si le chevalier se retrouve deux fois dans la même situation, que fait-il ensuite ? Et que faisait-il avant ?
3. Peut-on, depuis une situation, retrouver d'où l'on vient ? Servez-vous du fait qu'il n'y a que trois routes à un château.

## Solution

**Les situations.** Appelons *situation* le fait d'être sur une route $PQ$, parcourue de $P$ vers $Q$, en sachant de quel côté (droite ou gauche) le chevalier a tourné à $P$ pour s'engager sur cette route. Il y a un nombre **fini** de situations (nombre de routes $\times\, 2$ sens $\times\, 2$ côtés).

**La situation suivante est déterminée.** Dans la situation $(PQ, \text{côté } c)$, le chevalier arrive en $Q$ et doit tourner du côté **opposé** à $c$ : cela détermine la route $QR$ qu'il prend. La situation suivante est $(QR, \text{côté opposé à } c)$.

**La situation précédente est déterminée aussi.** Au château $Q$, il y a trois routes ; notons-les $a$, $b$, $c$ dans l'ordre où on les rencontre en tournant autour de $Q$. En arrivant par $a$, un virage à droite mène à $b$ et un virage à gauche mène à $c$ ; en arrivant par $b$, un virage à droite mène à $c$ et un virage à gauche mène à $a$ ; en arrivant par $c$, un virage à droite mène à $a$ et un virage à gauche à $b$. Pour un côté donné, la route de départ ne dépend donc que de la route d'arrivée, et réciproquement : connaissant la route $QR$ que prend le chevalier et le côté du virage fait en $Q$, on retrouve **la route par laquelle il est arrivé**. Autrement dit, la situation précédente est entièrement déterminée par la situation actuelle.

**Le chevalier revient à sa situation de départ.** Notons $s_0$ la situation du début (pour le premier château, on choisit le « côté fictif » du virage qui correspond au premier virage du chevalier), puis $s_1, s_2, \ldots$ les situations successives. Il n'y a qu'un nombre fini de situations : deux d'entre elles sont égales, $s_i = s_j$ avec $i < j$. Prenons $j$ le plus petit possible. Si $i > 0$, les situations précédentes $s_{i-1}$ et $s_{j-1}$ seraient toutes les deux la situation qui précède $s_i = s_j$, donc égales entre elles : on aurait déjà une répétition $s_{i-1} = s_{j-1}$, en contradiction avec le choix de $j$. Donc $i = 0$ : la situation $s_j$ est égale à $s_0$.

À ce moment-là, le chevalier est sur la même route que celle qu'il a prise au départ, dans le même sens : il vient de repartir du château de départ. **Il est donc revenu à son château de départ.** $\blacksquare$
