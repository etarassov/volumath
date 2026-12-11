---
id: "41918"
title: "Une figure sur l'échiquier avec k cases noires"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [echiquier, coloriage, graphe, connexite, maximum, majoration, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79259 ; Московская математическая олимпиада, 36-я (1973), 9 класс, 2-й тур, задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=79259"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/79259.html"
---

## Statement

Sur un échiquier infini, dont les cases sont alternativement noires et blanches, on trace une ligne brisée fermée, sans point double, qui suit les côtés des cases. À l'intérieur de cette ligne se trouvent exactement $k$ cases noires.

Quelle est la plus grande aire que peut avoir la figure délimitée par cette ligne ? (Chaque case a pour côté $1$.)

## Hints

1. Compte les cases blanches de la figure. Chaque case blanche touche-t-elle forcément une case noire de la figure ?
2. Une case noire a au plus quatre voisines blanches (par un côté). Combien de paires « case noire – case blanche voisine » y a-t-il au plus ?
3. La figure est d'un seul tenant. Construis-la case par case, en posant à chaque fois une case qui touche une case déjà posée : combien de paires de voisines crées-tu au moins à chaque étape ?
4. Pour construire un exemple, essaie de poser les cases noires en ligne, une sur deux, et de leur ajouter toutes leurs voisines blanches.

## Solution

**La réponse : $4k + 1$.**

Notons $w$ le nombre de cases blanches de la figure. Son aire est $k + w$.

**Un nombre de paires, compté de deux façons.** Appelons *paire de voisines* un couple formé d'une case noire et d'une case blanche de la figure qui ont un côté commun. Deux cases voisines ont toujours des couleurs différentes sur un échiquier, donc tout couple de cases voisines de la figure est une paire de voisines.

*Majoration.* Chaque case noire a au plus $4$ voisines. Il y a donc au plus $4k$ paires de voisines.

*Minoration.* La figure est d'un seul tenant : on peut aller de n'importe quelle case à n'importe quelle autre en passant de case en case par un côté commun. Construisons donc la figure en posant ses $k + w$ cases une par une, de façon que chaque nouvelle case touche une case déjà posée (on peut toujours le faire : c'est le même chemin que pour aller d'une case à l'autre). Chaque case posée, sauf la première, crée au moins une paire de voisines avec les cases précédentes. Il y a donc au moins $k + w - 1$ paires de voisines.

**Conclusion de la majoration.** On a
$$k + w - 1 \leq 4k, \quad \text{donc} \quad w \leq 3k + 1,$$
et l'aire $k + w$ est au plus $4k + 1$.

**Un exemple avec $4k + 1$ cases.** Posons une rangée de $2k + 1$ cases, avec les $k$ cases noires aux places $2, 4, \ldots, 2k$ de la rangée (une sur deux). Ajoutons une case au-dessus et une case en dessous de chacune de ces $k$ cases noires. Ces cases ajoutées sont toutes blanches. La figure compte $(2k + 1) + 2k = 4k + 1$ cases, dont exactement $k$ cases noires, et sa frontière est une ligne brisée fermée sans point double. Voici le cas $k = 3$ : l'aire est $13$.

![La figure pour k = 3 : trois cases noires, treize cases en tout](41918-figure-1.svg)

**Conclusion.** L'aire maximale est $4k + 1$.

## Going further

Dans la figure de l'exemple, compte les paires de voisines : trouves-tu l'égalité $k + w - 1 = 4k$ ? Que dit cette égalité sur la forme de la figure : peut-elle contenir un « trou » ou une boucle de cases ?
