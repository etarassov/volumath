---
id: "41621"
title: "Un tour des villes pour au plus m pièces"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [moyenne, double-comptage, permutations, contre-exemple, graphe]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65457 ; Турнир городов, XXXVII турнир (2015/16), осенний тур, базовый вариант, 10-11 класс, задача 4 et 8-9 класс, задача 5 (автор Бакаев Е.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65457"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65457.html"
---

## Statement

Un pays compte $100$ villes, et il existe un vol direct entre deux villes quelconques. Chaque vol
a un prix strictement positif (pas forcément entier), en pièces d'or, et le vol de $A$ vers $B$
coûte le même prix que le vol de $B$ vers $A$. Le prix moyen d'un vol est de $1$ pièce d'or.

Un voyageur veut visiter $m$ villes différentes en $m$ vols, en partant de sa ville natale et en y
revenant à la fin (sa ville natale compte parmi les $m$ villes). Peut-il toujours le faire en
dépensant au plus $m$ pièces d'or, quels que soient les prix,

1. si $m = 99$ ?
2. si $m = 100$ ?

## Hints

1. Pour $m = 99$, essaie de rendre très chers tous les vols qui partent de la ville natale.
2. Pour $m = 100$, le voyageur passe par toutes les villes. Considère **tous** les circuits
   possibles et calcule leur prix moyen.
3. Combien de circuits utilisent un vol donné de $A$ vers $B$ ?

## Solution

Il y a $\binom{100}{2} = 4\,950$ vols (en ne comptant pas le sens), et leur prix moyen est $1$ :
la somme de tous les prix vaut $4\,950$.

**1. Non, pas toujours.** Fixons tous les vols partant de la ville natale au prix de $\text{49,6}$
pièces. Ces $99$ vols coûtent ensemble $99 \times \text{49,6} = \text{4910,4}$ pièces. Il reste
$\text{39,6}$ pièces à répartir entre les $4\,851$ autres vols, par exemple en parts égales, ce qui
donne des prix positifs. La moyenne vaut bien $1$.

Tout circuit qui part de la ville natale et y revient utilise au moins deux vols touchant la ville
natale (le premier et le dernier), donc coûte au moins $2 \times \text{49,6} = \text{99,2} > 99$
pièces. **Le voyageur ne peut pas toujours faire $99$ vols pour au plus $99$ pièces.**

**2. Oui, toujours.** Avec $m = 100$, le voyageur visite toutes les villes. Un circuit est donné
par l'ordre dans lequel il visite les $99$ autres villes : il y a $99!$ circuits, chacun de $100$
vols.

Comptons combien de circuits utilisent un vol donné, dans un sens donné, de $A$ vers $B$.

- Si ni $A$ ni $B$ n'est la ville natale, il faut que $B$ vienne juste après $A$ dans l'ordre de
  visite : on colle $A$ et $B$ en un bloc et on range ce bloc avec les $97$ autres villes, soit
  $98!$ ordres.
- Si $A$ est la ville natale, $B$ doit être la première ville visitée : $98!$ ordres pour les
  autres. De même si $B$ est la ville natale, $A$ doit être la dernière : $98!$ ordres.

Chaque vol, dans chaque sens, est donc utilisé par exactement $98!$ circuits. En additionnant les
prix de tous les circuits, chaque vol est compté $2 \times 98!$ fois (une fois par sens et par
circuit), d'où un total de

$$2 \times 98! \times 4\,950 = 98! \times 9\,900 .$$

Le prix moyen d'un circuit est donc

$$\frac{98! \times 9\,900}{99!} = \frac{9\,900}{99} = 100 .$$

Comme le prix moyen des circuits vaut $100$, au moins un circuit coûte au plus $100$ pièces.
**Le voyageur peut toujours faire le tour des $100$ villes pour au plus $100$ pièces.**

## Going further

La même moyenne montre que le circuit le moins cher coûte au plus $100$ pièces, mais ne dit pas
comment le trouver. Trouver un tel circuit pour des prix quelconques est un problème célèbre et
difficile en informatique : le problème du voyageur de commerce.
