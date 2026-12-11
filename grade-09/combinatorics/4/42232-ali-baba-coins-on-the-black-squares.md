---
id: "42232"
title: "Ali Baba, la caverne en damier et les pièces sur les cases noires"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, chemin-hamiltonien, construction, parcours-en-serpent, damier]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 103766 ; олимпиада Название Математический праздник год Год 1993 класс 1 Класс 5,6 задача Номер 7"
  url: "https://problems.ru/view_problem_details_new.php?id=103766"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/103766.html"
---
## Statement

Ali Baba se tient, un grand sac de pièces à la main, dans un coin d'une caverne rectangulaire vide de $m \times n$ cases, coloriées en damier (noir et blanc). De sa case, il peut passer dans n'importe quelle case voisine (en haut, en bas, à droite ou à gauche). Chaque fois qu'il arrive dans une case, il doit **soit y déposer une pièce, soit y reprendre une pièce** (s'il y en a une ; une case vide l'oblige donc à y déposer une pièce).

Peut-il, après une promenade bien choisie, laisser **exactement une pièce** sur chaque case noire et **aucune** sur les cases blanches ?

## Hints

1. Il est possible de parcourir toutes les cases une seule fois, en « serpent » : une rangée de gauche à droite, la suivante de droite à gauche, etc.
2. Impose-toi la règle plus stricte : en arrivant dans une case qui contient déjà une pièce, on la reprend. Alors aucune case ne contient jamais deux pièces : chaque case est « vide » ou « pleine », et chaque passage change cet état.
3. Avance le long du serpent. Quand tu viens de quitter une case et qu'elle n'est pas dans le bon état, que se passe-t-il si tu reviens en arrière puis repars en avant ?

## Solution

**Un parcours en serpent.** On numérote les cases $c_1, c_2, \ldots, c_N$ (avec $N = mn$) dans l'ordre d'un parcours en serpent qui part du coin d'Ali Baba et passe une fois par chaque case : on suit la première rangée jusqu'au bout, on descend d'une case, on suit la deuxième rangée en sens inverse, et ainsi de suite. Deux cases consécutives du serpent sont voisines.

**Une règle plus stricte.** Ali Baba s'impose : en arrivant dans une case où il y a déjà une pièce, il la reprend ; en arrivant dans une case vide, il y dépose une pièce. Il respecte ainsi la règle du problème, et chaque case contient toujours $0$ ou $1$ pièce. Chaque passage dans une case **change son état** (de vide à pleine, ou de pleine à vide). Il dit qu'une case est *juste* si son état est celui voulu : pleine pour une case noire, vide pour une case blanche.

**Le procédé.** Ali Baba avance le long du serpent. Quand il vient d'arriver dans la case $c_{k+1}$, il regarde la case $c_k$ qu'il vient de quitter.

- Si $c_k$ est juste, il continue vers $c_{k+2}$.
- Sinon, il revient en $c_k$ (ce qui change l'état de $c_k$, qui devient juste), puis repart en $c_{k+1}$ (ce qui change de nouveau l'état de $c_{k+1}$, sans conséquence : on la contrôlera quand on la quittera).

Au départ, la case $c_1$ n'a jamais été visitée : elle est vide. Si elle doit être pleine, la règle ci-dessus la corrige dès le premier pas. Ainsi, de proche en proche, une fois que l'on est arrivé en $c_{k+1}$, les cases $c_1, \ldots, c_k$ sont toutes justes et le restent : le procédé ne retouche jamais une case derrière la case précédente.

**La dernière case.** Arrivé en $c_N$, Ali Baba sait que $c_1, \ldots, c_{N-1}$ sont justes. Si $c_N$ est juste, c'est fini. Sinon, il fait : retour en $c_{N-1}$ (qui devient fausse), avance en $c_N$ (qui devient juste), nouveau retour en $c_{N-1}$ (qui redevient juste). Toutes les cases sont alors justes.

**Conclusion.** Oui : Ali Baba peut laisser exactement une pièce sur chaque case noire et aucune sur les cases blanches.
