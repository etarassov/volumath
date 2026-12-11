---
id: "42010"
title: "Visiter les cent villes en au plus 196 vols"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, arbre, recurrence, minimum, construction]
adapted_from: null
see_also: ["42013"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30794 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», гл. 13 «Графы-2», № 16"
  url: "https://problems.ru/view_problem_details_new.php?id=30794"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30794.html"
---

## Statement

Dans un pays de $100$ villes, certaines paires de villes sont reliées par des lignes aériennes. On sait que, de chaque ville, on peut aller dans n'importe quelle autre (éventuellement avec des escales).

Montrer que l'on peut visiter **toutes** les villes (en partant d'une ville bien choisie) en faisant au plus

1. $198$ vols ;
2. $196$ vols.

## Hints

1. Gardez seulement assez de lignes pour que le réseau reste « d'un seul morceau », mais **sans aucune boucle** : on obtient un réseau en forme d'arbre.
2. Dans un arbre, il y a toujours une ville d'où ne part qu'une ligne (un « cul-de-sac »).
3. Pour la question 1, faites un parcours qui emprunte chaque ligne une fois dans chaque sens.
4. Pour la question 2, retirez un cul-de-sac et son unique ligne, appliquez le résultat à ce qui reste, puis réinsérez le cul-de-sac dans le parcours.

## Solution

**Étape 1 : se ramener à un arbre.** Tant que le réseau contient une boucle (un trajet fermé, sans ville répétée sauf la première), supprimons une ligne de cette boucle : on peut toujours aller d'une extrémité de la ligne à l'autre par le reste de la boucle, donc le réseau reste d'un seul morceau. Quand on ne peut plus rien supprimer, le réseau est d'un seul morceau et **sans boucle** : c'est un *arbre*. Un parcours de l'arbre est aussi un parcours du réseau initial. On étudie donc un arbre à $n$ villes ($n = 100$).

**Étape 2 : dans un arbre, il y a un cul-de-sac.** Partons d'une ville et avançons sans jamais faire demi-tour. On ne revient jamais dans une ville déjà visitée (ce serait une boucle), donc on finit par s'arrêter, et c'est forcément dans une ville d'où ne part qu'une ligne.

**Question 1 (198 vols).** Un arbre à $n$ villes a $n - 1$ lignes (on l'a vu : on enlève un cul-de-sac et sa ligne, $n - 1$ fois). Un parcours qui emprunte chaque ligne exactement deux fois, une fois dans chaque sens, visite toutes les villes : on le construit en retirant un cul-de-sac $A$ relié à $B$, en parcourant l'arbre restant, et en insérant l'aller-retour $B \to A \to B$ au moment où l'on passe en $B$. Il compte $2(n - 1) = 2 \times 99 = 198$ vols.

**Question 2 (196 vols).** Montrons par récurrence que, pour $n \ge 3$ villes, un arbre admet un parcours qui visite toutes les villes avec au plus $2n - 4$ vols.

*Initialisation.* Pour $n = 3$, l'arbre est une chaîne $X - Y - Z$ : le parcours $X \to Y \to Z$ a $2 = 2 \times 3 - 4$ vols.

*Hérédité.* Soit un arbre à $n \ge 4$ villes. Choisissons un cul-de-sac $A$, relié à la seule ville $B$. Retirons $A$ et sa ligne : il reste un arbre à $n - 1 \ge 3$ villes. Par hypothèse de récurrence, il a un parcours de longueur au plus $2(n-1) - 4 = 2n - 6$ qui visite toutes ses villes, dont $B$. Au moment où ce parcours passe par $B$, insérons $B \to A \to B$ : on ajoute $2$ vols et on visite $A$. Le parcours obtenu visite toutes les villes avec au plus $2n - 6 + 2 = 2n - 4$ vols.

Pour $n = 100$, cela donne $2 \times 100 - 4 = 196$ vols au plus.

**Conclusion.** On peut visiter les $100$ villes en au plus $196$ vols, donc a fortiori en au plus $198$.
