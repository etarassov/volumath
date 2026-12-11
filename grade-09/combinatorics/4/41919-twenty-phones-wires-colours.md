---
id: "41919"
title: "Les fils de vingt téléphones et leurs couleurs"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [graphe, degre, coloriage, minimum, construction, cycle-impair]
adapted_from: null
see_also: ["41834", "41920"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79528 ; Московская математическая олимпиада, 51-я (1988), 7 класс, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=79528"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/79528.html"
---

## Statement

Vingt téléphones sont reliés par des fils. Chaque fil relie deux téléphones, deux téléphones sont reliés par au plus un fil, et de chaque téléphone partent au plus deux fils.

On veut peindre chaque fil d'une seule couleur, de façon que les fils qui partent d'un même téléphone aient des couleurs différentes.

Quel est le plus petit nombre de couleurs qui suffit **toujours**, quelle que soit la façon dont les téléphones sont reliés ?

## Hints

1. Pour montrer que $2$ couleurs ne suffisent pas toujours, cherche une disposition de quelques téléphones où deux couleurs sont impossibles.
2. Pour trois couleurs, dessine un point par téléphone et un trait par fil. À quoi ressemblent les morceaux du dessin quand chaque point a au plus deux traits ?
3. Colorie un morceau en chaîne en alternant deux couleurs.
4. Colorie un morceau en boucle de la même façon, en réservant une troisième couleur pour un seul fil.

## Solution

**La réponse : $3$ couleurs.**

**Deux couleurs ne suffisent pas toujours.** Relions trois téléphones deux à deux (trois fils formant un triangle) et laissons les $17$ autres isolés. Deux fils du triangle partent toujours d'un téléphone commun : ils doivent donc avoir des couleurs différentes. Les trois fils sont deux à deux de couleurs différentes : il faut $3$ couleurs.

**Trois couleurs suffisent toujours.** Dessinons chaque téléphone par un point et chaque fil par un trait. De chaque point partent au plus deux traits. Si l'on part d'un trait et qu'on avance de point en point, il n'y a jamais de choix à faire ni de bifurcation : on suit une **chaîne** (qui s'arrête quand elle atteint un point avec un seul trait) ou bien on revient à son point de départ et on a une **boucle**. Le dessin se décompose donc en chaînes, en boucles et en points isolés, qui n'ont aucun point commun.

- *Une chaîne.* On colorie ses fils en alternant les couleurs $1$ et $2$ : deux fils consécutifs ont des couleurs différentes.
- *Une boucle de longueur paire.* On alterne encore les couleurs $1$ et $2$ ; au point où l'on referme la boucle, les deux fils ont des couleurs différentes car il y a un nombre pair de fils.
- *Une boucle de longueur impaire* (au moins $3$ puisque deux téléphones ne sont reliés que par un fil au plus). On colorie un fil avec la couleur $3$, puis les fils suivants en alternant $1$ et $2$ : $1, 2, 1, 2, \ldots$ en faisant le tour. Le dernier fil est de couleur $2$ (il y a un nombre pair de fils après le premier) et touche le premier fil, de couleur $3$ : tout est correct.

En colorant chaque morceau séparément, on obtient une coloration valable avec $3$ couleurs.

**Conclusion.** Le plus petit nombre de couleurs qui suffit toujours est $3$.

## Going further

Si de chaque téléphone partent au plus **trois** fils, montre que **cinq** couleurs suffisent toujours : colorie les fils un par un, et regarde à chaque fois combien de couleurs sont déjà interdites par les fils voisins.
