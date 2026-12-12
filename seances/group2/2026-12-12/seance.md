---
title: "Combinatoire : reconnaître le modèle"
group: "Groupe 2 : 1re et Terminale"
date: 2026-12-12
blocks:
  1:
    title: "Choisir, ordonner, compléter, et un premier graphe"
    exercises: ["41416", "41439", "41441", "41901"]
  2:
    title: "Une seule idée sous plusieurs habits"
    exercises: ["41450", "41221", "41442", "42005", "42323"]
  3:
    title: "Pour aller plus loin"
    exercises: ["41443", "41449", "42310", "41532", "41547"]
---

## Overview

**Le but de la séance.** Les élèves connaissent $\binom{n}{k}$ et le triangle de Pascal. Ils
savent faire un calcul. La séance leur demande autre chose : **reconnaître** de quel modèle un
problème est le déguisement. Un chemin dans un quadrillage, un mot écrit avec deux lettres,
une partie d'un ensemble, une répartition de boules dans des boîtes : tout cela se ramène à
« placer $k$ objets parmi $n$ places ». Les graphes sont un autre modèle de ce genre : des
villes et des routes, des enfants et leurs grands-pères, des lignes de bus et leurs arrêts.
Une fois la reformulation trouvée, la solution tient en quelques lignes.

**Deux sortes d'exercices, mélangées.** Environ deux exercices de dénombrement pour un exercice
de graphes (dix et quatre). Les élèves n'ont jamais vu de graphe : le vocabulaire est donné au tableau dans la
partie 1. Les exercices de graphes (les numéros 4, 8, 9 et 12) sont placés entre les
autres.

**Organisation.** Trois parties. Les deux premières sont pour tout le monde : neuf exercices,
du plus facile au plus difficile. La troisième est un tampon pour ceux qui avancent vite :
cinq exercices (les numéros 10 à 14) qui montent en difficulté. Les deux derniers sont
vraiment durs. Mieux vaut un exercice bien rédigé que cinq survolés. Chaque partie commence
par un court rappel au tableau.

**Les outils de la séance.**

1. *Choisir sans ordre* : $\binom{n}{k}$, la symétrie $\binom{n}{k} = \binom{n}{n-k}$, et
   « choisir ce qu'on garde » revient à « choisir ce qu'on laisse ».
2. *Compter le contraire* : « au moins un » se calcule par différence.
3. *Les étoiles et les barres* : répartir $n$ objets identiques en $k$ paquets, c'est placer
   $k - 1$ barres parmi $n + k - 1$ places.
4. *Compter deux fois* : dans un graphe, la somme des degrés est le double du nombre d'arêtes.
5. *Bijection* : deux ensembles ont autant d'éléments dès qu'on peut associer à chaque élément
   de l'un un élément de l'autre, et réciproquement. C'est l'outil des exercices 11 et 14.
6. *Le plus long chemin* : dans un graphe fini, on regarde un chemin qu'on ne peut plus
   prolonger. Exercice 8.

**Le fil rouge : le même problème sous des habits différents.** Deux familles.

- Les exercices 5, 6 et 7 ont la **même solution** : on place des « barres » ou des « pas vers
  le haut » parmi des positions. Ne pas le dire d'avance. Après la partie 2, demander : « Qu'ont
  en commun ces trois exercices ? » et faire écrire au tableau le modèle commun :

$$\text{un chemin} \;\leftrightarrow\; \text{un mot de } n \text{ lettres dont } k \text{ sont des } H \;\leftrightarrow\; \text{une partie à } k \text{ éléments d'un ensemble à } n \text{ éléments} \;\leftrightarrow\; \text{une répartition de boules en boîtes}$$

- Les exercices 9 et 12 se résolvent en **changeant ce qu'on appelle sommet et arête**. Au 9,
  les grands-pères sont les sommets et chaque enfant est une arête entre ses deux grands-pères.
  Au 12, chaque arrêt correspond à une paire de lignes : les lignes sont les sommets et les
  arrêts sont les arêtes du graphe complet à dix sommets. Le choix du modèle est toute la
  solution.

Le dernier exercice de la feuille (le 14) est une autre reformulation, plus surprenante : une
rotation de $45^\circ$ transforme un problème en deux problèmes indépendants.

**Une habitude à faire prendre.** Avant de se lancer dans un calcul, écrire une phrase :
« ce problème revient à compter ... ». Si on ne trouve pas la phrase, on n'a pas encore compris.

## Block 1

**À écrire au tableau.** Rappel : $\binom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$ est le nombre de parties à
$k$ éléments d'un ensemble à $n$ éléments. Deux propriétés à redire, parce que les exercices
les utilisent : $\binom{n}{k} = \binom{n}{n-k}$ (choisir ceux qu'on prend ou ceux qu'on laisse)
et la formule de Pascal $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ (l'élément $n$ est pris
ou non).

**À écrire au tableau : un graphe.** Des *sommets* et des *arêtes* qui relient certains d'entre
eux ; le *degré* d'un sommet est le nombre d'arêtes qui en partent. Un *chemin* est une suite
d'arêtes qui se suivent ; un graphe est *connexe* si deux sommets quelconques sont reliés par un
chemin ; un *cycle* est un chemin qui revient à son point de départ sans repasser par un même
sommet. Ne pas donner le lemme des poignées de main : c'est l'exercice 4.

**Les exercices.**

- Le 1 : $\binom{7}{4} = \binom{7}{3} = 35$. Rapide, c'est la symétrie.
- Le 2 : a) $4\binom{48}{9}$ (on choisit l'as, puis neuf cartes non-as). b) $\binom{52}{10} -
  \binom{48}{10}$ par le complémentaire. Piège classique : $4 \binom{51}{9}$ pour b) compte
  plusieurs fois les mains qui contiennent plusieurs as. Le faire remarquer si un élève tombe
  dedans.
- Le 3 : sur un fil **fermé**, il y a $30$ endroits où couper (pas $29$), et huit coupures
  donnent huit morceaux. Réponse : $\binom{30}{8} = 5\,852\,925$. Pour un fil **ouvert**, ce
  serait $\binom{29}{7}$ : demander la différence aux élèves, c'est la clé du problème.
- Le 4 : chaque poignée de main est annoncée par les deux invités, donc la somme des nombres
  annoncés est le double du nombre de poignées de main ; une somme paire a un nombre pair de
  termes impairs. Écrire la conclusion au tableau : **la somme des degrés est le double du
  nombre d'arêtes, et le nombre de sommets de degré impair est pair.**

## Block 2

**À écrire au tableau.** Un exemple à faire avec les élèves, sans formule :

*Combien y a-t-il de façons de placer $3$ boules identiques dans $4$ boîtes ?* On les range
sur une ligne, séparées par $3$ barres : $\circ\circ \mid \mid \mid \circ$ (boîtes de $2$, $0$, $0$
et $1$ boules). Un rangement est une suite de $6$ symboles dont $3$ sont des barres :
$\binom{6}{3} = 20$. Faire remarquer que le rangement ci-dessus se lit aussi comme un mot de six
lettres, ou comme un choix de trois places parmi six.

**Les exercices.**

- Le 5 : $\binom{m+n}{m}$ chemins. Un plus court chemin est un mot de $m + n$ lettres, avec
  $m$ lettres D (vers la droite) et $n$ lettres H (vers le haut). Pour $9$ colonnes et $5$
  rangées : $\binom{14}{5} = 2\,002$.
- Le 6 : $\binom{999}{2} = 498\,501$ et $\binom{1002}{2} = 501\,501$. La première sert de modèle :
  chaque $x_i$ est au moins $1$, on place deux barres parmi les $999$ « espaces » entre
  $1000$ étoiles. La deuxième s'en déduit en posant $x_i' = x_i + 1$.
- Le 7 : $\binom{34}{4} = 46\,376$. Les voix sont des étoiles et on place quatre barres.
- Le 8 : on prend un chemin le plus long possible, de $A_1$ à $A_k$, qui ne repasse jamais par une
  même ville. Une autre route partant de $A_1$ mènerait soit à une ville hors du chemin (on
  pourrait alors l'allonger), soit à une ville du chemin (on aurait une boucle). Donc de $A_1$ ne
  part qu'une route, et de même pour $A_k$. L'argument du « plus long chemin » est à retenir.
- Le 9 : les grands-pères sont les sommets, chaque enfant est une arête entre ses deux
  grands-pères. Deux arêtes quelconques ont un sommet commun : ou bien toutes les arêtes
  passent par un même sommet (et ce grand-père a les dix enfants), ou bien trois grands-pères
  $a$, $b$, $c$ se partagent tous les enfants ; il y a alors $20$ places de grand-père pour trois
  personnes, et l'un a au moins $7$ petits-enfants puisque $3 \times 6 = 18 < 20$.

**Débrief à faire à la fin de la partie.** Deux questions. « Les exercices 5, 6 et 7 ont-ils
quelque chose en commun ? » Réponse attendue : dans chaque cas, la solution est un nombre
$\binom{a}{b}$, et on peut mettre les objets en correspondance avec des mots de deux lettres
(chemin = mot D/H, répartition = mot étoile/barre, partie = mot oui/non). Puis : « Au 9,
pourquoi les enfants sont-ils les arêtes, et pas les sommets ? » Parce que chaque enfant
« relie » exactement deux grands-pères : c'est la définition d'une arête.

## Block 3

**Ces exercices sont un tampon.** Ils sont classés du plus accessible au plus difficile.
Les élèves qui ont terminé les neuf premiers exercices y passent dans l'ordre. Il n'est pas
nécessaire de les faire corriger tous.

- Le 10 : a) $n^n$ (chaque membre choisit un candidat, indépendamment). b) $\binom{2n-1}{n}$ :
  on répartit $n$ voix identiques entre $n$ candidats, avec $n$ étoiles et $n - 1$ barres.
  Vérifier avec $n = 2$ : $4$ votes publics, $3$ résultats secrets. La différence entre
  « public » et « secret » est la différence entre des **suites** et des **ensembles** de
  voix.
- Le 11 : $\binom{20}{10} = 184\,756$. Le calcul direct donne $\sum \binom{10}{k}^2$. La
  bijection qui le simplifie : un groupe à $k$ garçons et $k$ filles correspond à un groupe de
  $k$ garçons et $10 - k$ filles **non choisies**, soit à un choix de $10$ personnes parmi $20$.
  C'est l'identité de Vandermonde sans algèbre.
- Le 12 : oui, avec $\binom{10}{2} = 45$ arrêts. Pour chaque paire de lignes $\{k, l\}$, on
  place un arrêt desservi exactement par ces deux lignes. Huit lignes en laissent deux de côté,
  $k$ et $l$, et l'arrêt $\{k, l\}$ leur échappe ; neuf lignes n'en laissent qu'une, et chaque
  arrêt est desservi par deux lignes, donc par l'une des neuf. Même modèle que l'exercice 41447
  de la base (un cadenas par groupe de membres qui ne doit pas pouvoir ouvrir).
- Le 13 : $\binom{n}{4} + \frac{n(n-3)}{2} + 1$ parties ($4$, $11$, $25$, $50$ pour
  $n = 4, 5, 6, 7$). On trace les diagonales une à une : une diagonale qui en coupe $m$ déjà
  tracées est partagée en $m + 1$ segments, et chacun coupe une partie en deux. Donc chaque
  diagonale ajoute une partie et chaque point de croisement en ajoute une. Reste à compter les
  croisements, et c'est là la reformulation : **un point de croisement, c'est un choix de
  quatre sommets** (les deux diagonales d'un quadrilatère convexe se coupent une fois), d'où
  $\binom{n}{4}$. Faire d'abord dessiner $n = 4$ et $n = 5$ ; pour $n = 6$, prévenir que l'hexagone
  régulier a trois diagonales concourantes, il faut le dessiner un peu de travers.
- Le 14 : $\binom{2n}{n}^2$. Idée : un pas du chemin est une des quatre directions. Après
  rotation de $45^\circ$, un pas devient deux demi-pas indépendants, $\pm 1$ dans chaque
  coordonnée. Un chemin fermé de longueur $2n$ correspond à deux suites de $2n$ signes, chacune
  avec autant de $+$ que de $-$. C'est le seul exercice de la feuille où la reformulation
  n'est pas un habit, mais une vraie idée : le laisser pour la fin.
