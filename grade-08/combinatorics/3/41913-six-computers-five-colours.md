---
id: "41913"
title: "Six ordinateurs et cinq couleurs de câbles"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, construction, coloriage, tournoi, reformulation]
adapted_from: null
see_also: ["41531", "41903"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79450 ; Московская математическая олимпиада, 47-я (1984), 8 класс, задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=79450"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/79450.html"
---

## Statement

Six ordinateurs sont reliés deux à deux : chaque paire d'ordinateurs est reliée par son propre câble, ce qui fait $15$ câbles. On dispose de cinq couleurs.

Comment colorier chacun des $15$ câbles avec l'une des cinq couleurs, de façon que les cinq câbles qui partent de chaque ordinateur soient de cinq couleurs **différentes** ?

## Hints

1. Chaque ordinateur a cinq câbles et il y a cinq couleurs : chaque couleur apparaît donc une fois exactement à chaque ordinateur. Combien de câbles une couleur donnée doit-elle contenir ?
2. Une couleur doit donc former un groupe de câbles qui « couvre » les six ordinateurs, chacun une seule fois : trois câbles qui forment trois paires. Il faut en trouver cinq, sans que deux paires se répètent.
3. Pense à un tournoi de six équipes en cinq journées : chaque journée, chaque équipe joue une fois.
4. Place cinq ordinateurs sur un pentagone régulier et le sixième au centre. Pour la couleur $k$, relie le centre à l'ordinateur $k$, puis relie les ordinateurs symétriques par rapport à l'axe qui passe par $k$ et le centre.

## Solution

Numérotons les ordinateurs de $1$ à $6$. Voici une façon de choisir les couleurs. Chaque ligne du tableau donne les trois câbles d'une même couleur.

| Couleur | Câbles |
|---|---|
| couleur 1 | $\{1,6\}$, $\{2,5\}$, $\{3,4\}$ |
| couleur 2 | $\{2,6\}$, $\{3,1\}$, $\{4,5\}$ |
| couleur 3 | $\{3,6\}$, $\{4,2\}$, $\{5,1\}$ |
| couleur 4 | $\{4,6\}$, $\{5,3\}$, $\{1,2\}$ |
| couleur 5 | $\{5,6\}$, $\{1,4\}$, $\{2,3\}$ |

**Vérification.**

- Dans chaque ligne, les six numéros $1, 2, 3, 4, 5, 6$ apparaissent chacun exactement une fois : un ordinateur a donc exactement un câble de chaque couleur.
- Chacune des $15$ paires d'ordinateurs apparaît **exactement une fois** dans le tableau : on le vérifie en le parcourant (les cinq paires qui contiennent $6$ sont différentes, et les dix autres paires, deux par couleur, aussi). Chaque câble reçoit donc une seule couleur.

**Conclusion.** Cette coloration convient : à chaque ordinateur, les cinq câbles sont de cinq couleurs différentes.

## Going further

Si l'on pense aux ordinateurs comme à des équipes et aux couleurs comme à des journées, le tableau est le calendrier d'un tournoi où chacune des six équipes affronte chacune des autres, en cinq journées. Peut-on faire la même chose avec $5$ équipes ? Avec $8$ équipes ?
