---
id: "42313"
title: "Retirer une colonne sans créer de doublon"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 35
tags: [graphe, cycle, raisonnement-par-l-absurde, recurrence]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97761 ; журнал «Квант», 1980, № 12, задача М657 ; Турнир городов (Автор: Анджанс А.)"
  url: "https://problems.ru/view_problem_details_new.php?id=97761"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/97761.html"
---

## Statement

Un tableau carré $N \times N$ est rempli de nombres, et ses $N$ lignes sont deux à deux différentes (deux lignes sont différentes si elles ne coïncident pas dans toutes leurs cases).

Montrer qu'on peut supprimer une colonne de façon que les lignes du tableau obtenu soient encore deux à deux différentes.

## Hints

1. Supposons que ce soit impossible : pour chaque colonne, il existe deux lignes qui ne diffèrent que par cette colonne. Combien de telles paires de lignes a-t-on ?
2. Représentez les lignes par des points et chaque paire par un trait. Combien de points, combien de traits ?
3. Un dessin avec autant de traits que de points contient un circuit fermé (voir plus bas pourquoi). Que se passe-t-il quand on suit le circuit ?

## Solution

Raisonnons par l'absurde. Supposons que, quelle que soit la colonne $c$ supprimée, deux lignes deviennent égales. Cela signifie que, pour **chaque** colonne $c$, il existe deux lignes qui diffèrent **uniquement** dans la colonne $c$. Fixons, pour chaque colonne, une telle paire de lignes.

Dessinons un point pour chaque ligne du tableau ($N$ points) et, pour chaque colonne $c$, un trait entre les deux lignes de la paire choisie : on obtient $N$ traits. Ces traits sont tous différents : si deux colonnes $c \neq c'$ donnaient la même paire de lignes, ces deux lignes différeraient exactement dans la colonne $c$ et exactement dans la colonne $c'$, ce qui est impossible puisque $c \neq c'$.

**Un dessin à $N$ points et $N$ traits contient un circuit fermé.** Supposons le contraire. Prenons un chemin le plus long possible dans le dessin, qui ne repasse jamais par le même point. Son dernier point n'a qu'un seul trait : s'il en avait un autre, ce trait irait vers un point du chemin (sinon on pourrait allonger le chemin), ce qui fermerait un circuit. On supprime ce point et son trait ; on obtient un dessin sans circuit avec un point de moins et au plus un trait de moins. En répétant, on arrive à un seul point sans aucun trait : le dessin de départ avait donc au plus $N - 1$ traits. C'est contradictoire avec les $N$ traits que nous avons, donc il y a un circuit fermé.

**Le circuit mène à une contradiction.** Soit $L_1, L_2, \ldots, L_k$ les lignes d'un circuit ($k \geq 3$, car deux traits distincts ne relient pas la même paire), où $L_i$ et $L_{i+1}$ ne diffèrent que dans la colonne $c_i$, et $L_k$ et $L_1$ ne diffèrent que dans la colonne $c_k$. Les colonnes $c_1, \ldots, c_k$ sont toutes différentes (chaque trait vient d'une colonne différente). Dans la colonne $c_k$, les lignes $L_1$ et $L_2$ coïncident (elles ne diffèrent que dans $c_1 \neq c_k$), puis $L_2$ et $L_3$, etc. : toutes les lignes $L_1, \ldots, L_k$ ont la même valeur dans la colonne $c_k$. Mais $L_k$ et $L_1$ sont censées différer dans cette colonne. Contradiction. $\blacksquare$
