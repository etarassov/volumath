---
id: "42305"
title: "Le tournoi d'échecs des comédiens : combien de joueurs au plus ?"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, tournoi, coloriage, principe-des-tiroirs, maximum, construction]
adapted_from: null
see_also: ["0235"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65640 ; Московская устная олимпиада для 6-7 классов, 14-я, 2016, 7 класс, задача 7.9 (фольклор)"
  url: "https://problems.ru/view_problem_details_new.php?id=65640"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65640.html"
---

## Statement

Les comédiens d'un théâtre ont organisé un tournoi d'échecs. Chaque participant a joué exactement une fois contre chacun des autres. Une victoire rapporte $1$ point, un match nul $\text{0,5}$ point, une défaite $0$ point. On constate que **parmi trois participants quelconques, il y en a un qui a obtenu exactement $\text{1,5}$ point dans ses deux parties contre les deux autres**.

Quel est le plus grand nombre de joueurs possible dans un tel tournoi ?

## Hints

1. Regardez un groupe de trois joueurs. Si leurs trois parties sont toutes nulles, que valent les scores dans ce groupe ? Et si aucune n'est nulle ?
2. Il y a donc deux sortes de parties : les nulles et les décisives (avec un vainqueur). Que dit le point précédent des groupes de trois ?
3. Rappelez-vous l'exercice 0235 sur les six personnes : trois qui se connaissent ou trois qui s'ignorent.
4. Pour la construction avec cinq joueurs, faites une « ronde » où chacun bat le suivant.

## Solution

**Réponse : $5$ joueurs.**

**Ce qu'on peut dire de trois joueurs.** Dans un groupe de trois joueurs, regardons les trois parties entre eux.

- Si les trois parties sont nulles, chacun a $\text{0,5} + \text{0,5} = 1$ point : personne n'a $\text{1,5}$.
- Si aucune partie n'est nulle, les points de chacun sont des entiers : personne n'a $\text{1,5}$.

Comme la condition de l'énoncé est vérifiée dans tous les groupes de trois, **dans chaque groupe de trois joueurs il y a au moins une partie nulle et au moins une partie décisive.**

**Pas plus de $5$ joueurs.** Supposons qu'il y ait au moins $6$ joueurs, et gardons-en $6$. Colorions en bleu les parties décisives et en rouge les parties nulles. Prenons un joueur $P$. Il a $5$ parties, donc au moins trois sont de la même couleur, disons bleues, contre des joueurs $X$, $Y$, $Z$.

- Si l'une des parties $XY$, $YZ$, $XZ$ est bleue, par exemple $XY$, alors les parties entre $P$, $X$ et $Y$ sont toutes décisives : c'est interdit.
- Sinon $XY$, $YZ$ et $XZ$ sont toutes rouges, donc les trois parties entre $X$, $Y$, $Z$ sont toutes nulles : c'est interdit aussi.

Le raisonnement est le même si les trois parties de $P$ sont rouges. Dans tous les cas on obtient une contradiction, donc il y a au plus $5$ joueurs.

**Un tournoi à $5$ joueurs.** Les joueurs $A, B, C, D, E$ : $A$ bat $B$, $B$ bat $C$, $C$ bat $D$, $D$ bat $E$, $E$ bat $A$, et les cinq autres parties sont nulles. Les parties décisives forment un circuit à cinq joueurs, les parties nulles aussi. Dans un groupe de trois joueurs, les parties décisives sont une ou deux (jamais trois, car le circuit à cinq n'a pas de triangle ; jamais zéro non plus, car les parties nulles ne contiennent pas de triangle). On vérifie facilement les deux cas :

- deux parties décisives qui se suivent, comme $A$ bat $B$ et $B$ bat $C$ (et $AC$ nulle) : $A$ a $1 + \text{0,5} = \text{1,5}$ ✓.
- une seule partie décisive, comme $A$ bat $B$ avec $AC$ et $BC$ nulles : $A$ a $1 + \text{0,5} = \text{1,5}$ ✓.

Dans chaque groupe de trois, il y a donc bien un joueur à $\text{1,5}$ point. La réponse est $5$.
