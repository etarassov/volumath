---
id: "42025"
title: "Le filet de ficelles : celui qui détruit le dernier contour perd"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, jeu, strategie-gagnante, parite, cycle]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 111260 ; Окружная олимпиада (Москва), 2008, 10 класс, задача 6 (la solution renvoie à la задача 30310 pour la parité des contours)"
  url: "https://problems.ru/view_problem_details_new.php?id=111260"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/111260.html"
---

## Statement

Un filet rectangulaire de $m \times n$ carreaux est noué avec des ficelles de longueur $1$ : il a donc $m + 1$ lignes et $n + 1$ colonnes de nœuds, deux nœuds voisins étant reliés par une ficelle. Deux joueurs coupent à tour de rôle (au milieu) une ficelle non encore coupée. Quand il ne reste plus aucun **contour fermé** de ficelles, le joueur qui vient de faire le dernier coup a **perdu**.

Qui gagne avec un jeu parfait, et comment doit-il jouer ?

## Hints

1. Essayez avec $m = n = 1$ (un seul carreau, quatre ficelles), puis $m = 1$, $n = 2$.
2. Un coup est « sans danger » s'il laisse encore au moins un contour fermé. Quand un joueur est-il obligé de détruire le dernier contour ?
3. Combien de ficelles reste-t-il à ce moment-là ? Quelle est la parité de la longueur d'un contour fermé dans un quadrillage ?

## Solution

**Réponse.** Si $m + n$ est pair, le **deuxième** joueur gagne ; si $m + n$ est impair, c'est le **premier**. Le gagnant joue toujours un coup qui ne détruit pas le dernier contour fermé.

**Nombre de ficelles.** Il y a $m(n+1) + n(m+1) = 2mn + m + n$ ficelles, nombre de même parité que $m + n$.

**Quand un coup est-il « sans danger » ?** Un coup détruit le dernier contour s'il existe un seul contour fermé et si la ficelle coupée en fait partie. Sinon, le coup laisse au moins un contour : on dit qu'il est sans danger.

- S'il y a deux contours fermés ou plus, il existe une ficelle dont la coupure laisse un contour : si chaque ficelle appartenait à tous les contours, il n'y aurait qu'un contour.
- S'il n'y a qu'un contour fermé, couper une ficelle qui n'en fait pas partie est sans danger.

Donc un joueur est obligé de détruire le dernier contour **seulement quand toutes les ficelles restantes forment exactement un contour fermé**, sans aucune autre ficelle.

**Parité.** Dans un quadrillage, colorions les nœuds en damier (noir et blanc) : chaque ficelle relie un nœud noir et un nœud blanc, donc un contour fermé en alterne les couleurs et contient un nombre **pair** de ficelles. Si, à ce moment-là, il reste $L$ ficelles formant un contour, $L$ est pair, et on a déjà coupé $2mn + m + n - L$ ficelles, nombre de même parité que $m + n$.

**Stratégie gagnante.** Chaque joueur joue des coups sans danger tant qu'il le peut. Si les deux le font, la partie arrive à une position où il ne reste qu'un contour fermé, après un nombre de coups de même parité que $m + n$, et c'est au joueur suivant de couper, donc de perdre.

- Si $m + n$ est pair, un nombre pair de coups ont été joués : c'est au premier joueur de jouer, il perd. Le **deuxième** joueur gagne en jouant toujours sans danger.
- Si $m + n$ est impair, un nombre impair de coups ont été joués : c'est au deuxième joueur de jouer, il perd. Le **premier** joueur gagne.

Si le perdant décide de détruire le dernier contour plus tôt, il perd aussi, plus vite.

## Going further

Pour $m = n = 1$ (quatre ficelles, un seul carré), le premier joueur doit couper une ficelle du carré : il détruit le seul contour et perd, ce qui est cohérent avec $m + n = 2$ pair.
