---
id: "41909"
title: "Cent villes et quatre-vingt-dix-huit routes fermées"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, connexite, raisonnement-par-l-absurde, denombrement]
adapted_from: null
see_also: ["13457", "41908", "41820"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31074 ; книга Иванов С.В. «Математический кружок», гл. 5 «Графы», задача 6"
  url: "https://problems.ru/view_problem_details_new.php?id=31074"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31074.html"
---

## Statement

Un pays compte $100$ villes. Au départ, deux villes quelconques sont reliées par une route directe. Puis on ferme $98$ routes.

Montrer que l'on peut toujours aller de n'importe quelle ville à n'importe quelle autre en suivant des routes restées ouvertes.

## Hints

1. Raisonne par l'absurde : suppose qu'une ville $A$ ne puisse pas rejoindre une ville $B$. Considère l'ensemble de toutes les villes que l'on peut atteindre depuis $A$.
2. Si ce groupe compte $n$ villes, combien de villes y a-t-il en dehors ? Que peut-on dire des routes entre ces deux groupes ?
3. Combien de routes y avait-il au départ entre un groupe de $n$ villes et un groupe de $100 - n$ villes ?
4. Montre que $n(100 - n) \geq 99$ pour tout $n$ entre $1$ et $99$ en développant $(n-1)(99-n)$.

## Solution

Supposons le contraire : depuis une ville $A$, on ne peut pas atteindre toutes les autres villes. Notons $G$ le groupe formé de $A$ et de toutes les villes que l'on peut atteindre depuis $A$. Si $n$ est le nombre de villes de $G$, alors $1 \leq n \leq 99$, et il y a $100 - n$ villes en dehors de $G$.

Aucune route ouverte ne relie une ville de $G$ à une ville extérieure, sinon la ville extérieure serait atteignable depuis $A$ et ferait partie de $G$. Or au départ, **chaque** ville de $G$ était reliée à **chaque** ville extérieure. Il y avait donc $n(100 - n)$ telles routes, et elles ont toutes été fermées.

Calculons : 
$$n(100 - n) - 99 = -n^2 + 100n - 99 = (n - 1)(99 - n).$$
Comme $1 \leq n \leq 99$, les deux facteurs $n - 1$ et $99 - n$ sont positifs ou nuls, donc $n(100 - n) \geq 99$.

On aurait donc fermé au moins $99$ routes, alors qu'on n'en a fermé que $98$. C'est une contradiction.

**Conclusion.** Quelles que soient les $98$ routes fermées, on peut encore aller de n'importe quelle ville à n'importe quelle autre.

## Going further

Montre que $99$ routes bien choisies suffisent pour séparer une ville du reste du pays. Que peut-on en conclure sur le nombre minimal de routes à fermer pour que le pays se coupe en deux morceaux ?
