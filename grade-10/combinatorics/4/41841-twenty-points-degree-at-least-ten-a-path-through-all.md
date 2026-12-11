---
id: "41841"
title: "Vingt points, degré au moins dix : un chemin qui passe partout"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [graphe, degre, chemin, hamiltonien, connexite, raisonnement-par-l-absurde, principe-des-tiroirs, principe-extremal]
adapted_from: null
see_also: ["8912"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31091 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 23"
  url: "https://problems.ru/view_problem_details_new.php?id=31091"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31091.html"
---

## Statement

Dans un réseau de $20$ villes, chaque ville est reliée directement (par une route) à au moins $10$ autres villes. Montrer qu'il existe un trajet qui passe **une et une seule fois** par chacune des $20$ villes.

## Hints

1. Montre d'abord qu'on peut aller de n'importe quelle ville à n'importe quelle autre : deux villes non reliées ont-elles une voisine commune ?
2. Considère un trajet qui passe au maximum de villes différentes, sans jamais repasser deux fois par la même. Où mènent les routes de sa première ville et de sa dernière ?
3. Montre qu'on peut en faire un trajet **fermé** qui passe par les mêmes villes.
4. Si ce trajet fermé ne passe pas par toutes les villes, utilise la première question pour l'allonger.

## Solution

**Le réseau est connexe.** Deux villes $U$ et $W$ non reliées ont chacune au moins $10$ voisines parmi les $18$ autres villes. Comme $10 + 10 = 20 > 18$, elles ont au moins une voisine commune : on peut aller de $U$ à $W$. Si $U$ et $W$ sont reliées, c'est direct.

**Un plus long trajet.** Parmi tous les trajets qui ne passent jamais deux fois par la même ville, choisissons-en un qui passe par le plus de villes possible : $v_1, v_2, \ldots, v_k$. Toutes les voisines de $v_1$ sont sur ce trajet (sinon, on pourrait l'allonger au début), de même pour celles de $v_k$.

*On peut fermer le trajet.* Considérons les $k - 1$ entiers $i = 1, 2, \ldots, k - 1$. 
- Appelons $A$ l'ensemble des $i$ tels que $v_1$ soit reliée à $v_{i+1}$ ; comme $v_1$ a au moins $10$ voisines, toutes sur le trajet, et aucune autre que $v_2, \ldots, v_k$, on a $|A| \geqslant 10$.
- Appelons $B$ l'ensemble des $i$ tels que $v_k$ soit reliée à $v_i$ ; de même $|B| \geqslant 10$.

Les deux ensembles sont contenus dans $\{1, \ldots, k - 1\}$. Si $k \leqslant 20$, alors $k - 1 \leqslant 19 < 20 \leqslant |A| + |B|$, donc $A$ et $B$ ont un élément commun $i$ : $v_1$ est reliée à $v_{i+1}$ et $v_k$ est reliée à $v_i$. Le trajet fermé
$$v_1, v_2, \ldots, v_i, v_k, v_{k-1}, \ldots, v_{i+1}, v_1$$
passe une fois par chacune des villes $v_1, \ldots, v_k$ et revient au départ.

*On peut l'allonger si $k < 20$.* Supposons $k < 20$. Il existe une ville $x$ hors du trajet. Comme le réseau est connexe, il existe une route entre une ville du trajet fermé et une ville hors de celui-ci (sinon on ne pourrait pas aller du trajet à $x$) : soit $v$ la ville du trajet et $y$ la ville hors du trajet. En partant de $y$, on va jusqu'à $v$, puis on fait le tour du trajet fermé en terminant juste avant de revenir sur $v$ : on obtient un trajet qui passe par $k + 1$ villes différentes. C'est plus long que le trajet choisi : contradiction.

Donc $k = 20$.

**Conclusion :** le plus long trajet passe par les $20$ villes : il existe un trajet qui passe une fois par chaque ville.
