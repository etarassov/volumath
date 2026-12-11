---
id: "41659"
title: "Recouvrir un échiquier avec des triangles noirs et blancs"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [denombrement, principe-multiplicatif, echiquier, pavage, coloriage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98232 ; Турнир городов, 21-й, 1999/2000 (автор Васильев Н.Б.). Le résultat 4^n pour un échiquier n × n a été vérifié par ordinateur pour n = 1, 2, 3"
  url: "https://problems.ru/view_problem_details_new.php?id=98232"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98232.html"
---

## Statement

Un carré $8 \times 8$ est découpé en $64$ cases $1 \times 1$. On le recouvre avec des triangles rectangles isocèles : chaque case est couverte par deux triangles, obtenus en coupant la case suivant l'une de ses deux diagonales. Il y a $64$ triangles noirs et $64$ triangles blancs.

Un recouvrement est dit **correct** si deux triangles qui ont un côté commun ont toujours des couleurs différentes.

Combien y a-t-il de recouvrements corrects ?

## Hints

1. Combien y a-t-il de façons de remplir une case seule ? Les deux triangles d'une même case ont-ils la même couleur ?
2. Remplissez l'échiquier case par case, ligne après ligne, en commençant par le coin en haut à gauche. Pour une case de la première ligne, que dit son voisin de gauche ?
3. Pour une case qui a un voisin à gauche et un voisin au-dessus, combien de remplissages restent possibles ?

## Solution

**Une case seule.** Elle est coupée par une diagonale ($2$ choix), puis un des deux triangles est noir et l'autre blanc ($2$ choix) : les deux triangles d'une case ont un côté commun, donc des couleurs différentes. Une case peut être remplie de $4$ façons.

**Remplissage ligne par ligne.** On remplit les cases dans l'ordre de lecture. Chaque côté commun entre deux cases est vérifié au moment où on remplit la seconde des deux cases.

- *Première case* (en haut à gauche) : $4$ façons.
- *Reste de la première ligne.* Une case n'a qu'un voisin déjà rempli, celui de gauche. Le triangle de ce voisin qui touche le côté commun a une certaine couleur $G$. Pour chacune des deux diagonales, le triangle de la nouvelle case qui touche ce côté doit avoir la couleur opposée à $G$, ce qui fixe aussi la couleur de l'autre triangle. Il y a donc $2$ façons (le choix de la diagonale). Pour les $7$ cases suivantes : $2^7$ façons.
- *Première colonne.* De même, avec le voisin du dessus : $2^7$ façons.
- *Case qui a un voisin à gauche et un voisin au-dessus.* Notons $G$ la couleur du triangle de gauche qui touche le côté commun, et $H$ celle du triangle du dessus qui touche son côté commun.
  - Avec la diagonale montante (du coin en bas à gauche au coin en haut à droite), le triangle en haut à gauche touche les deux côtés : il doit différer à la fois de $G$ et de $H$. C'est possible seulement si $G = H$, et alors tout est imposé.
  - Avec la diagonale descendante (du coin en haut à gauche au coin en bas à droite), le triangle en bas à gauche touche le côté de gauche et le triangle en haut à droite touche le côté du haut : ils doivent avoir pour couleurs les opposées de $G$ et de $H$, et être de couleurs différentes entre eux. C'est possible seulement si $G \neq H$, et alors tout est imposé.

  Selon que $G = H$ ou non, **exactement une** des deux diagonales convient, et le coloriage de la case est imposé : $1$ façon.

**Total.** Le nombre de recouvrements corrects est $4 \times 2^7 \times 2^7 \times 1 = 2^{16} = 65\,536$.

On a bien $64$ triangles noirs et $64$ blancs, automatiquement : chaque case contient un triangle de chaque couleur.

**Il y a $2^{16} = 65\,536$ recouvrements corrects.**
