---
id: "41817"
title: "Trente équipes, quatre-vingt-deux matchs, deux conférences"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [parite, graphe, double-comptage, raisonnement-par-l-absurde, tournoi]
adapted_from: null
see_also: ["41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65749 ; Всероссийская олимпиада по математике, 2015/16, окружной этап, 10.1 и 11.1"
  url: "https://problems.ru/view_problem_details_new.php?id=65749"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65749.html"
---

## Statement

Une ligue de basket compte $30$ équipes. Pendant la saison régulière, chaque équipe joue $82$ matchs contre d'autres équipes de la ligue (deux équipes peuvent se rencontrer plusieurs fois).

Les dirigeants peuvent-ils répartir les équipes (pas forcément en deux groupes égaux) entre une conférence Est et une conférence Ouest, et organiser le calendrier de façon que les matchs entre équipes de conférences différentes forment **exactement la moitié** de tous les matchs ?

## Hints

1. Combien y a-t-il de matchs en tout ?
2. Note $k$ le nombre d'équipes de l'Est, $x$ le nombre de matchs entre deux équipes de l'Est, et $z$ le nombre de matchs entre l'Est et l'Ouest. Compte de deux façons les participations des équipes de l'Est.
3. Montre que $z$ est pair, puis compare à la moitié du nombre total de matchs.

## Solution

**Nombre total de matchs.** Chaque match fait jouer deux équipes. Il y a donc $\dfrac{30 \times 82}{2} = 1230$ matchs, et la moitié vaut $615$, un nombre **impair**.

**Le nombre de matchs entre conférences est pair.** Soit $k$ le nombre d'équipes de l'Est, $x$ le nombre de matchs joués entre deux équipes de l'Est, et $z$ le nombre de matchs entre une équipe de l'Est et une de l'Ouest. Additionnons les nombres de matchs joués par les équipes de l'Est : cela fait $82\,k$. Un match Est contre Est est compté deux fois, un match Est contre Ouest une seule fois :
$$82\,k = 2x + z.$$
Donc $z = 82\,k - 2x$ est pair.

**Conclusion.** Pour que les matchs entre conférences fassent la moitié des matchs, il faudrait $z = 615$, qui est impair : c'est impossible. **Non**, les dirigeants ne le peuvent pas.
