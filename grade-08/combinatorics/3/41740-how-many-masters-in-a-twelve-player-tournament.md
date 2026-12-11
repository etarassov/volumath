---
id: "41740"
title: "Combien de maîtres dans un tournoi à douze joueurs ?"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [tournoi, double-comptage, raisonnement-par-l-absurde, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 103880 ; Математический праздник, 2002, 7 класс, задача 6 (автор Е. Иванова)"
  url: "https://problems.ru/view_problem_details_new.php?id=103880"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/103880.html"
---

## Statement

Douze joueurs disputent un tournoi d'échecs : chacun joue exactement une partie contre chacun des autres. Une victoire rapporte $1$ point, une partie nulle $\frac{1}{2}$ point et une défaite $0$ point.

Un joueur obtient le titre de maître s'il marque **plus de $70\,\%$** des points qu'il aurait eus en gagnant toutes ses parties.

a) Est-il possible que $7$ joueurs obtiennent le titre ?

b) Est-il possible que $8$ joueurs l'obtiennent ?

## Hints

1. Chaque joueur dispute $11$ parties. Combien de points faut-il pour être maître ?
2. Pour a), imaginez que sept joueurs battent tous les autres et font match nul entre eux.
3. Pour b), comptez les points que huit maîtres marqueraient ensemble. Combien de points peuvent-ils prendre aux quatre autres ? Combien de points sont en jeu dans les parties qu'ils jouent entre eux ?

## Solution

Chaque joueur dispute $11$ parties. Pour être maître, il faut plus de $\text{0,7} \times 11 = \text{7,7}$ points. Comme les scores sont des multiples de $\frac{1}{2}$, il faut au moins $8$ points.

**a) Oui.** Supposons que sept joueurs gagnent toutes leurs parties contre les cinq autres et fassent match nul entre eux. Chacun des sept marque $5$ points contre les cinq autres et $6 \times \frac{1}{2} = 3$ points contre les six autres membres du groupe, soit $8$ points. Les sept joueurs sont maîtres.

**b) Non.** Supposons que $8$ joueurs soient maîtres. Ensemble, ils ont au moins $8 \times 8 = 64$ points. Comptons ces points autrement.

- Contre les $4$ autres joueurs, chacun des huit marque au plus $4$ points, soit au plus $8 \times 4 = 32$ points pour le groupe.
- Entre eux, les huit jouent $\frac{8 \times 7}{2} = 28$ parties, et chaque partie distribue exactement $1$ point. Ces parties rapportent donc exactement $28$ points au groupe.

Les huit maîtres ont donc au plus $32 + 28 = 60$ points, alors qu'il leur en faudrait au moins $64$. C'est impossible.

**Réponse : a) oui ; b) non.**
