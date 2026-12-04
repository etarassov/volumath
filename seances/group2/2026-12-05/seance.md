---
title: "Angles dans un cercle"
group: "Groupe 2 : 1re et Terminale"
date: 2026-12-05
blocks:
  1:
    title: "L'angle inscrit"
    exercises: ["41161", "41181", "41162", "41188", "41163", "41182", "41164", "41185", "41165", "41184"]
  2:
    title: "Cordes, sécantes et tangente"
    exercises: ["41166", "41187", "41167", "41186", "41168", "41183"]
---

## Overview

**D'où viennent les exercices.** Deux feuilles du stage MathCool d'août 2026, traduites en
entier :

- les exercices impairs (1, 3, 5, ..., 15) sont la feuille de géométrie « Углы в окружности »
  (groupe « Маги и Джинны », K. T. Gadakhabadze), problèmes 1 à 8 dans l'ordre ;
- les exercices pairs (2, 4, ..., 16) viennent de la feuille « Десятичная запись числа »
  (groupe « Земляные элементали », A. A. Pronina), sur l'écriture décimale. Son problème 1 (le
  dernier chiffre de $x^2$ quand $x$ finit par $4$) est laissé de côté, trop facile ; son
  exemple 00 est devenu la question b) de l'exercice 8.

**Pourquoi ce mélange.** La géométrie est le cœur de la séance. Les exercices d'écriture
décimale sont courts et d'un niveau 4e : ils servent de respiration entre deux chasses aux
angles, et chacun repose sur la même idée, écrire $\overline{abc} = 100a + 10b + c$. Ils sont
faciles pour des élèves de 1re et de Terminale, sauf le 16, qui demande une idée. Un élève
bloqué sur un exercice de géométrie peut passer au suivant et revenir ensuite.

**Pourquoi la géométrie.** Le théorème de l'angle inscrit n'est plus au programme, ni au
collège ni au lycée. Les élèves de 1re et de Terminale le rencontreront pourtant dans tous les
concours (Olympiades, Concours général, Animath). La séance le présente avec ses conséquences,
puis le fait travailler sur des exercices courts. Ces exercices sont classés en seconde dans la
base : ils sont faciles pour ce groupe une fois le théorème connu, ce qui laisse le temps de
soigner la rédaction.

**Organisation.** Deux parties, chacune ouverte par un rappel au tableau. Dans chaque partie,
les exercices vont du plus facile au plus difficile, en alternant géométrie et écriture
décimale. La note de chaque partie dit lesquels sont pour tout le monde.

**Une notation à fixer.** On mesure un arc en degrés : la mesure de l'arc $AB$ est celle de
l'angle au centre $\widehat{AOB}$ qui l'intercepte. Deux points découpent le cercle en deux
arcs ; il faut toujours dire lequel, en général « l'arc $AB$ qui ne contient pas $C$ ».

**L'habitude à faire prendre.** Pour chaque angle inscrit, dire à voix haute sur quel arc il
s'appuie : celui qui ne contient pas son sommet. Presque toutes les erreurs de géométrie
viennent de là, et l'exercice 1 b) est fait pour les faire apparaître.

## Block 1

**À écrire au tableau : la géométrie.**

1. *Théorème de l'angle inscrit.* Un angle inscrit est égal à la moitié de l'arc sur lequel il
   s'appuie, c'est-à-dire à la moitié de l'angle au centre qui intercepte le même arc.
2. *Conséquence 1.* Deux angles inscrits qui s'appuient sur le même arc sont égaux.
3. *Conséquence 2.* Un angle inscrit qui s'appuie sur un diamètre est droit.
4. *Cordes égales.* Deux cordes égales sous-tendent des arcs égaux, et réciproquement.

**La preuve, à faire au tableau.** Elle prend cinq minutes et ces élèves peuvent la suivre.
Soit $\widehat{ABC}$ inscrit dans un cercle de centre $O$. Si $O$ est sur $[BC]$, le triangle
$OAB$ est isocèle en $O$, et l'angle extérieur $\widehat{AOC}$ vaut la somme des deux angles à
la base, soit $2\,\widehat{ABC}$. Dans le cas général, on trace le diamètre issu de $B$ et on
ajoute (ou on soustrait) deux angles du premier cas.

**À écrire au tableau : l'écriture décimale.** La notation $\overline{abc}$ désigne le nombre
dont les chiffres sont $a$, $b$, $c$, et $\overline{abc} = 100a + 10b + c$. Faire l'exercice 2
au tableau comme exemple : c'est l'exemple 0 de la feuille d'origine.

**Les exercices.**

- Pour tout le monde : 1 à 5. Le 1 se fait en quelques minutes ; le b) montre qu'un angle
  inscrit peut être obtus quand son sommet est sur le petit arc. Le 3 n'utilise que la
  conséquence 2 et un cas d'égalité des triangles.
- Le 5 se résout en « déplaçant » deux angles jusqu'au sommet $B$ grâce à la conséquence 1. Le
  faire corriger au tableau : c'est la technique de toute la séance.
- Pour ceux qui avancent : 6 à 10. Les 7 et 9 sont deux calculs d'arcs. Le 9 se généralise :
  dans tout pentagone inscrit $ABCDE$, la somme des angles en $B$ et en $D$ vaut $180^\circ$
  plus la moitié de l'arc $AE$ qui ne contient pas les autres sommets.
- Dans l'exercice 8, faire remarquer la variante du corrigé pour a) : on fait apparaître
  $a + b$ au lieu de remplacer $b$ par $7 - a$.

## Block 2

**À écrire au tableau.** Trois théorèmes qui découlent du premier.

1. *Angle entre une tangente et une corde.* L'angle entre la tangente en $A$ et la corde $[AB]$
   est égal à la moitié de l'arc $AB$ compris dans cet angle. C'est le cas limite de l'angle
   inscrit, quand le sommet glisse jusqu'en $A$.
2. *Deux cordes qui se coupent.* Si les cordes $[AB]$ et $[CD]$ se coupent en $M$, alors
   $\widehat{AMC}$ est la demi-somme des arcs $AC$ et $BD$.
3. *Deux sécantes issues d'un point extérieur.* Si les droites $(AB)$ et $(CD)$ se coupent en un
   point $M$ extérieur au cercle, alors $\widehat{AMC}$ est la demi-différence des arcs $AC$ et
   $BD$.

Les théorèmes 2 et 3 se démontrent en une ligne avec l'angle extérieur d'un triangle : le
laisser chercher aux plus rapides.

**Les exercices.**

- Pour tout le monde : 11 et 12. Le corrigé du 11 le fait avec la seule somme des angles d'un
  triangle, puis avec les théorèmes 2 et 3. Montrer les deux.
- Le 13 se fait de même avec la somme des angles d'un triangle, ou en une ligne avec le
  théorème 2.
- Le 14 a un piège : il faut compter aussi les nombres comme $11$, dont les deux chiffres sont
  égaux. Sans eux, la somme serait un multiple de $22$, et $231$ est impair.
- Le 15 est le plus difficile en géométrie. La solution la plus courte n'utilise pas la
  tangente-corde : le rayon $[OE]$ est perpendiculaire à la tangente, donc à $(MK)$, donc $E$
  est sur la médiatrice de $[MK]$. C'est la même idée que « le pôle Sud » (milieu de l'arc et
  bissectrice), à signaler aux élèves qui le connaissent.
- Le 16 demande une idée : un nombre moins la somme de ses chiffres est toujours un multiple
  de $9$. Le relier à l'exercice 2, où un nombre moins son renversé est un multiple de $99$.
