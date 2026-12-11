---
id: "42012"
title: "Dessiner sans lever le crayon : au plus deux sommets impairs"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [graphe, chemin-eulerien, degre, parite, recurrence, demonstration]
adapted_from: null
see_also: ["2023", "0234", "41936"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30806 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», гл. 13 «Графы-2», № 28"
  url: "https://problems.ru/view_problem_details_new.php?id=30806"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30806.html"
---

## Statement

Un dessin est formé de points et de traits qui relient certains points deux à deux. On suppose que l'on peut aller de n'importe quel point à n'importe quel autre en suivant les traits. Le *degré* d'un point est le nombre de traits qui en partent, et un point est *impair* si son degré est impair.

Montrer que si le dessin a **au plus deux points impairs**, on peut le tracer d'un seul geste, sans lever le crayon et en passant **exactement une fois** sur chaque trait.

## Hints

1. Commencez par le cas où tous les points sont pairs. On cherche un tracé qui revient à son point de départ.
2. Quand tous les degrés sont pairs et qu'il y a au moins un trait, il y a une boucle : avancez sans jamais revenir sur le trait par lequel vous êtes arrivé.
3. Retirez les traits de cette boucle. Que deviennent les degrés ? Que devient le dessin ?
4. Pour deux points impairs $A$ et $B$, ajoutez un point $N$ relié à $A$ et à $B$, pour retomber dans le premier cas.

## Solution

**Cas où tous les points sont pairs.** On montre, par récurrence sur le nombre de traits, que tout dessin relié dont tous les degrés sont pairs se trace d'un seul geste en revenant au point de départ.

*Initialisation.* Sans trait, il n'y a rien à tracer.

*Hérédité.* Soit un dessin relié, de degrés tous pairs, avec au moins un trait. Aucun point n'est de degré $1$ (un degré pair, non nul puisque le dessin est relié) : de chaque point partent au moins deux traits. Partons donc d'un point et avançons toujours par un trait différent de celui par lequel on est arrivé : c'est toujours possible. Comme il y a un nombre fini de points, on finit par revenir sur un point déjà visité, et on obtient une **boucle** : un trajet fermé qui ne passe qu'une fois par chacun de ses points.

Effaçons les traits de cette boucle (mais pas ses points). Chaque point de la boucle perd exactement deux traits, donc tous les degrés restent pairs. Le dessin se sépare en plusieurs morceaux reliés (certains peuvent se réduire à un point isolé), qui ont chacun moins de traits que le dessin de départ, et dont chacun contient au moins un point de la boucle (le dessin initial étant relié). Par hypothèse de récurrence, chaque morceau se trace d'un seul geste en revenant à son point de départ.

On trace alors le dessin entier ainsi : on parcourt la boucle ; la première fois que l'on arrive sur un point d'un morceau non encore tracé, on trace ce morceau en entier, en revenant à ce point, puis on continue la boucle. À la fin, on est revenu au départ, et chaque trait a été tracé une fois.

**Cas de deux points impairs $A$ et $B$.** (Le nombre de points impairs est toujours pair, donc il n'y a pas d'autre cas : il y en a zéro ou deux.) Ajoutons un nouveau point $N$, relié à $A$ et à $B$ par deux nouveaux traits. Le nouveau dessin est relié, et tous ses degrés sont pairs : $A$ et $B$ ont gagné chacun un trait, et $N$ est de degré $2$. D'après le premier cas, il se trace d'un seul geste en revenant à son point de départ. On peut choisir ce point de départ en $N$, et alors le tracé commence par $N \to A$ (ou $N \to B$) et finit par $B \to N$ (ou $A \to N$). En supprimant ces deux traits ajoutés, il reste un tracé qui va de $A$ à $B$ (ou de $B$ à $A$) en passant exactement une fois sur chaque trait du dessin d'origine.

**Conclusion.** Un dessin relié avec zéro ou deux points impairs se trace sans lever le crayon, en passant une seule fois sur chaque trait.

## Going further

Réciproquement, un tel tracé exige au plus deux points impairs, comme on le voit en regardant un point que l'on traverse sans y finir : on y entre et on en sort, donc on y utilise ses traits deux par deux. C'est le raisonnement des ponts de Königsberg.
