---
title: "Combinatoire : reconnaître le modèle"
group: "Groupe 2 : 1re et Terminale"
date: 2026-12-12
blocks:
  1:
    title: "Choisir, ordonner, compléter"
    exercises: ["41416", "41439", "41441", "41202"]
  2:
    title: "Une seule idée sous plusieurs habits"
    exercises: ["41450", "41221", "41445", "41442"]
  3:
    title: "Pour aller plus loin"
    exercises: ["41244", "41443", "41449", "41333", "41547"]
---

## Overview

**Le but de la séance.** Les élèves connaissent $\binom{n}{k}$ et le triangle de Pascal. Ils
savent faire un calcul. La séance leur demande autre chose : **reconnaître** de quel modèle un
problème est le déguisement. Un chemin dans un quadrillage, un mot écrit avec deux lettres,
une partie d'un ensemble, une répartition de boules dans des boîtes : tout cela se ramène à
« placer $k$ objets parmi $n$ places ». Une fois la reformulation trouvée, le calcul tient en
une ligne.

**Organisation.** Trois parties. Les deux premières sont pour tout le monde : huit exercices,
du plus facile au plus difficile. La troisième est un tampon pour ceux qui avancent vite :
cinq exercices (les numéros 9 à 13) qui montent en difficulté. Les deux derniers (le 12 et le
13) sont vraiment durs. Mieux vaut un exercice bien rédigé que cinq survolés. Chaque partie
commence par un court rappel au tableau.

**Les outils de la séance.**

1. *Choisir sans ordre* : $\binom{n}{k}$, la symétrie $\binom{n}{k} = \binom{n}{n-k}$, et
   « choisir ce qu'on garde » revient à « choisir ce qu'on laisse ».
2. *Compter le contraire* : « au moins un » se calcule par différence.
3. *Diviser par les symétries* : des équipes sans nom ni numéro, un collier sans début ni fin.
4. *Les étoiles et les barres* : répartir $n$ objets identiques en $k$ paquets, c'est placer
   $k - 1$ barres parmi $n + k - 1$ places.
5. *Bijection* : deux ensembles ont autant d'éléments dès qu'on peut associer à chaque élément
   de l'un un élément de l'autre, et réciproquement. C'est l'outil des exercices 11 et 13.
6. *Inclusion-exclusion* : exercice 12.

**Le fil rouge : le même problème sous des habits différents.** Les exercices 5, 6, 7 et 8
ont la **même solution** : on place des « barres » ou des « marches vers le haut » parmi des
positions. Ne pas le dire d'avance. Après la partie 2, demander : « Qu'ont en commun ces
quatre exercices ? » et faire écrire au tableau le modèle commun :

$$\text{un chemin} \;\leftrightarrow\; \text{un mot de } n \text{ lettres dont } k \text{ sont des } H \;\leftrightarrow\; \text{une partie à } k \text{ éléments d'un ensemble à } n \text{ éléments} \;\leftrightarrow\; \text{une répartition de boules en boîtes}$$

Le dernier exercice de la feuille (le 13) est une autre reformulation, plus surprenante : une
rotation de $45^\circ$ transforme un problème en deux problèmes indépendants.

**Une habitude à faire prendre.** Avant de se lancer dans un calcul, écrire une phrase :
« ce problème revient à compter ... ». Si on ne trouve pas la phrase, on n'a pas encore compris.

## Block 1

**À écrire au tableau.** Rappel : $\binom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$ est le nombre de parties à
$k$ éléments d'un ensemble à $n$ éléments. Deux propriétés à redire, parce que les exercices
les utilisent : $\binom{n}{k} = \binom{n}{n-k}$ (choisir ceux qu'on prend ou ceux qu'on laisse)
et la formule de Pascal $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ (l'élément $n$ est pris
ou non).

**Les exercices.**

- Le 1 : $\binom{7}{4} = \binom{7}{3} = 35$. Rapide, c'est la symétrie.
- Le 2 : a) $4\binom{48}{9}$ (on choisit l'as, puis neuf cartes non-as). b) $\binom{52}{10} -
  \binom{48}{10}$ par le complémentaire. Piège classique : $4 \binom{51}{9}$ pour b) compte
  plusieurs fois les mains qui contiennent plusieurs as. Le faire remarquer si un élève tombe
  dedans.
- Le 3 : sur un fil **fermé**, il y a $30$ endroits où couper (pas $29$), et huit coupures
  donnent huit morceaux. Réponse : $\binom{30}{8} = 5\,852\,925$. Pour un fil **ouvert**, ce
  serait $\binom{29}{7}$ : demander la différence aux élèves, c'est la clé du problème.
- Le 4 : $\dfrac{15!}{(5!)^3 \, 3!} = 126\,126$ répartitions, et $3 \times 126\,126 = 378\,378$ choix de
  deux équipes. On divise par $3!$ parce que les équipes n'ont pas de nom : sans cela, chaque
  répartition serait comptée $3!$ fois. Le lien entre a) et b) : choisir deux équipes, c'est
  choisir une répartition puis la troisième équipe, qui ne joue pas.

## Block 2

**À écrire au tableau.** Un exemple à faire avec les élèves, sans formule :

*Combien y a-t-il de façons de placer $3$ boules identiques dans $4$ boîtes ?* On les range
sur une ligne, séparées par $3$ barres : $\circ\circ \mid \mid \mid \circ$ (boîtes de $2$, $0$, $0$ et $1$ boules). Un rangement est
une suite de $6$ symboles dont $3$ sont des barres : $\binom{6}{3} = 20$. Faire remarquer que le
rangement ci-dessus se lit aussi comme un mot de six lettres, ou comme un choix de trois
places parmi six.

**Les exercices.**

- Le 5 : $\binom{m+n}{m}$ chemins. Un plus court chemin est un mot de $m + n$ lettres, avec
  $m$ lettres D (vers la droite) et $n$ lettres H (vers le haut). Pour $9$ colonnes et $5$
  rangées : $\binom{14}{5} = 2\,002$.
- Le 6 : $\binom{999}{2} = 498\,501$ et $\binom{1002}{2} = 501\,501$. La première sert de modèle :
  chaque $x_i$ est au moins $1$, on place deux barres parmi les $999$ « espaces » entre
  $1000$ étoiles. La deuxième s'en déduit en posant $x_i' = x_i + 1$.
- Le 7 : a) $2^{28}$ : chaque case intermédiaire est visitée ou non. b) $\binom{28}{6} =
  376\,740$ (six cases intermédiaires parmi vingt-huit). C'est le même problème qu'un chemin
  qu'on découpe en pas.
- Le 8 : $\binom{34}{4} = 46\,376$. Les voix sont des étoiles et on place quatre barres.

**Débrief à faire à la fin de la partie.** Demander : « les exercices 5, 6, 7 b) et 8 ont-ils
quelque chose en commun ? » Réponse attendue : dans chaque cas, la solution est un nombre
$\binom{a}{b}$, et on peut mettre les objets en correspondance avec des mots de deux lettres
(chemin = mot D/H, répartition = mot étoile/barre, partie = mot oui/non). Demander ensuite aux
élèves d'inventer un cinquième habit : par exemple, placer des jetons dans des cases, ou les
solutions entières de $x_1 + \cdots + x_k = n$.

## Block 3

**Ces exercices sont un tampon.** Ils sont classés du plus accessible au plus difficile.
Les élèves qui ont terminé les huit premiers exercices y passent dans l'ordre. Il n'est pas
nécessaire de les faire corriger tous.

- Le 9 : $\binom{8}{5} = 56$. Astuce des « espaces » : on range d'abord les sept livres non
  choisis, ce qui crée huit espaces (un avant, un après, six entre deux), et on choisit cinq
  espaces parmi huit pour y glisser un livre choisi. Même idée que dans la partie 2 : se
  ramener à un modèle connu.
- Le 10 : a) $n^n$ (chaque membre choisit un candidat, indépendamment). b) $\binom{2n-1}{n}$,
  on répartit $n$ voix identiques entre $n$ candidats : étoiles et barres, avec $n$ étoiles
  et $n - 1$ barres. Vérifier avec $n = 2$ : $4$ votes publics, $3$ résultats secrets. La différence entre
  « public » et « secret » est la différence entre des **suites** et des **ensembles** de
  voix.
- Le 11 : $\binom{20}{10} = 184\,756$. Le calcul direct donne $\sum \binom{10}{k}^2$. La
  bijection qui le simplifie : un groupe à $k$ garçons et $k$ filles correspond à un groupe de
  $k$ garçons et $10 - k$ filles **non choisies**, soit à un choix de $10$ personnes parmi $20$.
  C'est l'identité de Vandermonde sans algèbre.
- Le 12 : $30!\displaystyle\sum_{m=0}^{30}\frac{(-1)^m}{m!}$ (nombre de dérangements), environ
  $30!/e$. Faire la formule d'inclusion-exclusion pour $n = 3$ avant de généraliser : les
  élèves doivent d'abord voir « on retranche, on rajoute, on retranche ».
- Le 13 : $\binom{2n}{n}^2$. Idée : un pas du chemin est une des quatre directions. Après
  rotation de $45^\circ$, un pas devient deux demi-pas indépendants, $\pm 1$ dans chaque
  coordonnée. Un chemin fermé de longueur $2n$ correspond à deux suites de $2n$ signes, chacune
  avec autant de $+$ que de $-$. C'est le seul exercice de la feuille où la reformulation
  n'est pas un habit, mais une vraie idée : le laisser pour la fin.
