---
id: "41623"
title: "Le pays des linguistes"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 50
tags: [denombrement, majoration, graphe, double-comptage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65676 ; Московская математическая олимпиада, LXXIX (2016), 9 класс, задача 6 (автор Райгородский А.М.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65676"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65676.html"
---

## Statement

Au pays des linguistes, on parle $n$ langues. Le pays compte $m$ habitants ; chacun parle
exactement trois langues, et deux habitants différents ne parlent jamais exactement les mêmes trois
langues. Deux habitants peuvent se parler sans interprète quand ils ont au moins une langue en
commun.

On appelle $k$ le plus grand nombre d'habitants que l'on peut réunir de façon que deux quelconques
d'entre eux puissent se parler sans interprète. On sait que

$$11n \leq k \leq \frac{m}{2} .$$

Montrer qu'il existe au moins $mn$ paires d'habitants qui ne peuvent pas se parler sans interprète.

## Hints

1. Prends un groupe $B$ de $k$ habitants qui peuvent tous se parler deux à deux, et un habitant
   $X$ hors de $B$. Pourquoi existe-t-il dans $B$ quelqu'un, $X'$, qui ne peut pas parler à $X$ ?
2. Un habitant de $B$ qui peut parler à $X$ peut aussi parler à $X'$. Que peux-tu dire de ses trois
   langues ?
3. Combien d'habitants, au plus, parlent une langue donnée de $X$ et une langue donnée de $X'$ ?

## Solution

Soit $B$ un groupe de $k$ habitants qui peuvent tous se parler deux à deux. Il y a $m - k$
habitants hors de $B$.

**Un habitant hors de $B$.** Soit $X$ un habitant qui n'est pas dans $B$. Si $X$ pouvait parler à
tous les membres de $B$, on pourrait l'ajouter à $B$ et obtenir un groupe de $k + 1$ habitants qui
se parlent tous, contrairement à la définition de $k$. Il existe donc dans $B$ un habitant $X'$
qui n'a aucune langue en commun avec $X$.

Comptons les membres $Y$ de $B$ qui peuvent parler à $X$. Un tel $Y$ a une langue $a$ en commun
avec $X$. Comme $Y$ et $X'$ sont tous deux dans $B$, ils peuvent se parler : $Y$ a aussi une langue
$b$ en commun avec $X'$. Les langues de $X$ et celles de $X'$ sont différentes, donc $a \neq b$, et
les trois langues de $Y$ sont $a$, $b$ et une troisième langue.

Il y a $3$ choix pour $a$ (parmi les langues de $X$), $3$ choix pour $b$ (parmi celles de $X'$), et
moins de $n$ choix pour la troisième langue. Comme deux habitants n'ont jamais les mêmes trois
langues, au plus $3 \times 3 \times n = 9n$ habitants peuvent être un tel $Y$.

Ainsi, au moins $k - 9n$ membres de $B$ ne peuvent pas parler à $X$.

**Le total.** On obtient, pour chacun des $m - k$ habitants $X$ hors de $B$, au moins $k - 9n$
paires $\{X, Y\}$, avec $Y$ dans $B$, qui ne peuvent pas se parler. Ces paires sont toutes
différentes, puisque chacune contient un seul habitant hors de $B$. Il y en a donc au moins
$(m - k)(k - 9n)$.

Or $k \leq \frac{m}{2}$ donne $m - k \geq \frac{m}{2}$, et $k \geq 11n$ donne $k - 9n \geq 2n$. Les
deux facteurs sont positifs, donc

$$(m - k)(k - 9n) \geq \frac{m}{2} \times 2n = mn .$$

**Il y a au moins $mn$ paires d'habitants qui ne peuvent pas se parler sans interprète.**
