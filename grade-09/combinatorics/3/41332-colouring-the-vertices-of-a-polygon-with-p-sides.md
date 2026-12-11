---
id: "41332"
title: "Colorier les sommets d'un polygone à p côtés"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, coloriage, rotations, nombres-premiers, symetrie]
adapted_from: null
see_also: ["41308", "41312"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60743 ; Алфутова Н.Б., Устинов А.В. «Алгебра и теория чисел», МЦНМО, 2002, задача 04.117"
  url: "https://problems.ru/view_problem_details_new.php?id=60743"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60743.html"
---

## Statement

Soit $p$ un nombre premier. On colorie les sommets d'un polygone régulier à $p$ côtés avec $a$ couleurs
(chaque sommet reçoit une couleur, on n'est pas obligé d'utiliser toutes les couleurs). Deux coloriages
qui se superposent par une rotation du polygone sont considérés comme **identiques**.

Combien y a-t-il de coloriages différents ?

## Hints

1. Oublie d'abord les rotations : combien y a-t-il de coloriages en tout ?
2. Combien de coloriages n'utilisent qu'une couleur ? Ils sont immobiles quand on tourne le polygone.
3. Pour les autres, combien de coloriages obtient-on en tournant l'un d'eux de toutes les façons possibles ?
   Pourquoi la primalité de $p$ intervient-elle ?

## Solution

**Tous les coloriages.** Chacun des $p$ sommets reçoit l'une des $a$ couleurs : il y a $a^p$ coloriages
si l'on distingue les rotations.

**Les coloriages d'une seule couleur.** Il y en a $a$. Une rotation ne les change pas : chacun est
seul dans son groupe de coloriages identiques. Cela fait $a$ coloriages différents.

**Les autres.** Prenons un coloriage qui utilise au moins deux couleurs, et tournons le polygone d'un
angle $k \times \dfrac{360^\circ}{p}$, pour $k = 0, 1, \ldots, p-1$. Cela donne $p$ coloriages ;
montrons qu'ils sont **tous différents**. Supposons que deux de ces rotations, d'angles
$k$ et $l$ avec $0 \le k < l \le p-1$, donnent le même coloriage. Alors la rotation de $l - k$ crans
(avec $0 < l-k < p$) laisse le coloriage inchangé. Comme $p$ est premier, $l - k$ est premier avec $p$ :
en répétant cette rotation, on atteint tous les décalages possibles, par exemple le décalage d'un cran.
Tourner d'un seul cran laisserait donc le coloriage inchangé, de sorte que deux sommets voisins ont
toujours la même couleur et que tout le polygone est d'une seule couleur : c'est absurde.

Ainsi, chaque groupe de coloriages identiques qui n'utilise pas une seule couleur contient
exactement $p$ coloriages. Il y a $a^p - a$ coloriages de ce genre, donc $\dfrac{a^p - a}{p}$ groupes.

**Conclusion.** Le nombre de coloriages différents est
$$\frac{a^p - a}{p} + a.$$

*Remarque.* Ce nombre est un entier : $p$ divise $a^p - a$ pour tout entier $a$. C'est le petit théorème
de Fermat, que ce dénombrement démontre.
