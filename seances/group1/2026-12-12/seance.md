---
title: "Combinatoire : compter malin"
group: "Groupe 1 : 4e et 3e"
date: 2026-12-12
blocks:
  1:
    title: "Compter par étapes, et un premier graphe"
    exercises: ["41626", "41234", "41901"]
  2:
    title: "Le complémentaire, et la parité des degrés"
    exercises: ["41569", "41237", "41801"]
  3:
    title: "L'ordre compte-t-il ? Choisir deux parmi n"
    exercises: ["41548", "41403", "41818"]
  4:
    title: "Même problème, autre habit"
    exercises: ["41633"]
  5:
    title: "Pour aller plus loin"
    exercises: ["41445", "42004", "42207", "41447"]
---

## Overview

**Le but de la séance.** Faire le tour des outils de base du dénombrement avec des exercices
courts, découvrir les graphes, et montrer qu'un problème difficile devient facile quand on le
reconnaît sous un autre habit. Les élèves connaissent déjà le principe multiplicatif et le
principe additif. Ils n'ont pas encore vu $\binom{n}{k}$ : il est introduit au tableau dans la
partie 3, à partir de l'exercice du « petit-déjeuner, déjeuner, dîner ». Ils n'ont jamais vu
de graphe : le mot est introduit au tableau dans la partie 1.

**Deux sortes d'exercices, mélangées.** Environ deux exercices de dénombrement pour un exercice
de graphes. Les exercices de graphes (les numéros 3, 6, 9, 12 et 13) sont placés entre les
autres : ils changent le rythme, et chacun reprend une idée de dénombrement de la même partie.

**Organisation.** Cinq parties. Les quatre premières sont pour tout le monde : dix exercices
courts, du plus facile au plus difficile. La cinquième est un tampon pour ceux qui avancent
vite : quatre exercices (les numéros 11 à 14) qui montent en difficulté. Il n'est pas
nécessaire de les faire tous : mieux vaut un exercice bien compris qu'un survol. Chaque partie
commence par un rappel au tableau, puis les élèves cherchent.

**Les outils de la séance.**

1. *Compter par étapes* : un choix après l'autre, on multiplie. On commence par la case qui
   pose problème (un premier chiffre qui ne peut pas être $0$, par exemple).
2. *Passer au complémentaire* : pour « au moins un », on compte tous les cas, puis ceux qui ne
   conviennent pas, et on soustrait.
3. *Compter avec l'ordre, puis diviser* : si l'ordre ne compte pas, on compte d'abord avec
   l'ordre et on divise par le nombre d'ordres possibles. C'est l'origine de $n(n-1)/2$ et de
   $\binom{n}{k}$.
4. *Compter deux fois la même chose* : chaque poignée de main a deux mains, chaque segment a
   deux extrémités. C'est l'outil de base des graphes.
5. *Reconnaître un problème connu* : chemins, parties d'un ensemble, paires, graphes. C'est le
   fil rouge de la séance, voir plus bas.

**Le fil rouge : le même problème sous des habits différents.** Plusieurs exercices de la
feuille ont la même solution. Ne pas le dire d'avance. Après chaque partie concernée, poser la
question « qu'ont en commun ces exercices ? » et laisser les élèves trouver. Les familles de la
séance :

- **Compter deux fois** : le 3 a) (chaque poignée de main est comptée par deux invités) et le
  8 (chaque segment a deux extrémités) sont le même calcul. Un segment entre deux des $n$
  points, c'est une poignée de main entre deux des $n$ personnes.
- **La parité des degrés** : le 3 b), le 6 (des élèves et leurs amis) et le 9 (dessiner d'un
  seul trait). Dans chaque cas, on compte les points d'où part un nombre impair de traits.
- **Les paires** : le 7 b) et le 8. On compte avec l'ordre, puis on divise.
- **Les parties d'un ensemble** : le 10 a) (descendre un escalier) et le 11 a) (la tour sur la
  bande) : chaque élément est « pris » ou « laissé », d'où une puissance de $2$.

**Pas de division sans raison.** Chaque fois qu'on divise, faire dire aux élèves pourquoi :
chaque résultat est compté exactement le même nombre de fois.

## Block 1

**À écrire au tableau : le principe multiplicatif.** Si on fait un premier choix de $a$ façons,
puis un deuxième choix de $b$ façons *quel que soit le premier*, il y a $a \times b$ façons en
tout. Deux exemples à faire ensemble : les mots de deux lettres avec un alphabet de trois
lettres (on peut les écrire tous, $9$) et les mots de deux lettres sans répéter une lettre ($6$).

**À écrire au tableau : un graphe.** Des points (les *sommets*) et des traits qui relient
certains d'entre eux (les *arêtes*). Le *degré* d'un sommet est le nombre d'arêtes qui en
partent. Dessiner un exemple avec cinq élèves et leurs amitiés, et faire calculer les degrés.
Ne pas donner le lemme des poignées de main : c'est l'exercice 3.

**Les exercices.**

- Le 1 se fait en une ligne. Le chiffre $0$ n'est pas impair : il n'y a donc rien à exclure,
  contrairement à l'exercice suivant. Réponse : $5^4 = 625$.
- Le 2 : un palindrome est décidé par ses trois premiers chiffres. Le premier ne peut pas
  être $0$. Réponse : $9 \times 10 \times 10 = 900$. Idée à faire retenir : on compte les
  choix **libres**, le reste est imposé.
- Le 3 est le premier exercice de graphes, et le plus important. a) Chaque poignée de main est
  annoncée deux fois, une fois par chacun des deux invités : la somme des nombres annoncés est
  le double du nombre de poignées de main. b) Une somme paire contient un nombre pair de
  termes impairs. Faire écrire au tableau la conclusion : **dans un graphe, la somme des
  degrés est le double du nombre d'arêtes, et le nombre de sommets de degré impair est pair**.
  Elle sert aux exercices 6 et 9.

## Block 2

**À écrire au tableau : le complémentaire.** « Au moins un » est souvent plus facile à compter
par le contraire : « aucun ». On écrit

$$\text{nombre de cas qui conviennent} = \text{nombre de cas possibles} - \text{nombre de cas qui ne conviennent pas}.$$

Faire remarquer que le contraire de « au moins un six » est « aucun six », et non pas « un seul
six ». Les élèves se trompent presque toujours là-dessus.

**Les exercices.**

- Le 4 : $6^3 - 5^3 = 216 - 125 = 91$. Les élèves qui énumèrent par cas (un six, deux six, trois
  six) trouvent aussi $91$ : le laisser faire, puis comparer les deux méthodes, la seconde est
  plus courte.
- Le 5 : $90\,000 - 8 \times 9^4 = 37\,512$. Le piège est le premier chiffre : pour « aucun $8$ », il
  a huit choix possibles ($1$ à $9$ sauf $8$), pas neuf.
- Le 6 : non. Il y aurait $9 + 10 = 19$ élèves avec un nombre impair d'amis, et ce nombre doit
  être pair d'après l'exercice 3. On peut aussi calculer la somme des degrés,
  $9 \times 3 + 11 \times 4 + 10 \times 5 = 121$, qui est impaire. Demander aux élèves de
  dessiner le graphe : ils voient vite qu'ils n'y arrivent pas, et le 3 dit pourquoi.

## Block 3

**À écrire au tableau : compter avec l'ordre, puis diviser.** Faire l'exercice 7 a) en commun :
trois prisonniers pour trois repas différents, $25 \times 24 \times 23 = 13\,800$. Puis
la question b) : on libère trois prisonniers, l'ordre ne compte plus. Un même groupe de trois
a été compté $3 \times 2 \times 1 = 6$ fois (le nombre de façons de les ranger), donc

$$\frac{25 \times 24 \times 23}{3 \times 2 \times 1} = 2\,300.$$

On note ce nombre $\binom{25}{3}$ (« 3 parmi 25 »). De même, choisir deux objets parmi $n$ sans
ordre : $\binom{n}{2} = \dfrac{n(n-1)}{2}$.

**Les exercices.**

- Le 7 a) et b) : $13\,800$ et $2\,300$.
- Le 8 : $\dfrac{n(n-1)}{2}$, avec $15$ pour $n = 6$. De chaque point partent $n - 1$ segments,
  et chaque segment est compté deux fois, une fois par extrémité. **C'est exactement le calcul
  de l'exercice 3 a)** : $n$ points tous reliés forment un graphe où tous les degrés valent
  $n - 1$.
- Le 9 : a) non, b) oui, c) non. Quand on dessine d'un seul trait, chaque passage par un point
  utilise deux traits, un pour arriver et un pour repartir. Seuls le point de départ et le point
  d'arrivée peuvent avoir un nombre impair de traits. Le rectangle avec ses diagonales a quatre
  sommets de degré $3$ : impossible. Le pentagone avec toutes ses diagonales a cinq sommets de
  degré $4$ : possible, en faisant le tour puis l'étoile $A \to C \to E \to B \to D \to A$.
  L'hexagone avec toutes ses diagonales a six sommets de degré $5$ : impossible. Les croisements
  de diagonales ont toujours un degré pair, ils ne changent rien. Raconter les sept ponts de
  Königsberg à la correction.

**Débrief à faire à la fin de la partie : « qu'ont en commun les exercices 3, 6, 8 et 9 ? »**
Laisser les élèves répondre. Il faut arriver à : dans chaque cas, on compte des traits par
leurs extrémités, et chaque trait est compté deux fois. Cela donne une formule ($n(n-1)/2$) ou
une parité (un nombre pair de points de degré impair).

## Block 4

**Le même escalier, deux questions.** La descente vient en premier, parce qu'elle se fait
sans calcul dès qu'on voit le bon modèle. La montée demande une récurrence : ne pas l'écrire
au tableau avant, c'est la question b) elle-même.

**L'exercice.**

- Le 10 a) : $2^9 = 512$. Les élèves essaient souvent de compter les sauts un par un : les
  laisser chercher un peu, puis demander de combien de façons chaque marche peut être traitée.
  En descente, chaque marche est soit « utilisée », soit « sautée », et ces choix sont libres.
  Les élèves qui trouvent une formule en $2^n$ par récurrence ($v_n = 2 v_{n-1}$) ont aussi
  raison.
- Le 10 b) : $89$. Les élèves qui reprennent l'idée du a) voient vite qu'elle ne marche plus :
  on ne peut pas sauter deux marches de suite. Les aider avec « d'où vient-on au dernier
  saut ? ». Le dernier saut part de la marche $n - 1$ ou de la marche $n - 2$, donc
  $u_n = u_{n-1} + u_{n-2}$ : $1, 2, 3, 5, 8, 13, 21, 34, 55, 89$. L'écrire au tableau à la
  correction.
- Le message : **un même escalier, deux questions, deux modèles.** La question a) est le choix
  d'une partie de l'ensemble des marches, la question b) est une suite de sauts. Il faut se
  demander à chaque fois de quel problème connu on est proche.
- Garder cette idée de « partie d'un ensemble » pour l'exercice 11 a), où la même chose revient
  sur une bande de cases.

## Block 5

**Ces exercices sont un tampon.** Les élèves qui ont fini la partie 4 y passent dans l'ordre.
Le 11 est accessible à presque tous, le 14 est difficile.

- Le 11 a) : $2^{28}$, parce que chaque case intermédiaire est visitée ou non (même modèle que
  l'exercice 10 a)). Le 11 b) : $6$ cases intermédiaires parmi $28$, soit
  $\binom{28}{6} = 376\,740$.
- Le 12 : $56$ routes, une de moins que de villages. a) On part d'un village et on avance sans
  jamais faire demi-tour ; comme il n'y a qu'un itinéraire entre deux villages, on ne repasse
  jamais par le même, et la marche s'arrête dans un village d'où ne part qu'une route. b) On
  supprime ce village et sa route, et on recommence. Ce graphe s'appelle un **arbre** : le mot
  peut être donné à la correction.
- Le 13 : on prend deux équipes $X$ et $Y$ à égalité, $X$ ayant battu $Y$. Comme $Y$ a autant de
  victoires que $X$ et a perdu contre $X$, il existe une équipe $C$ battue par $Y$ et non battue
  par $X$ : $X$ bat $Y$, $Y$ bat $C$, $C$ bat $X$. Faire dessiner les flèches (le vainqueur vers le
  vaincu) : c'est un graphe orienté.
- Le 14 : $\binom{9}{5} = 126$ cadenas et $4 \times 126 = 504$ clés. Un cadenas par groupe de cinq
  membres : les quatre autres en ont la clé. Pour les plus rapides, signaler l'exercice 41448 de
  la base (dix candidats et le nombre minimal de questions, $\binom{10}{4} = 210$), qui est le
  même problème avec d'autres nombres.

**Débrief final, si le temps le permet.** Au tableau, quatre colonnes : *compter deux fois*,
*parité des degrés*, *parties d'un ensemble*, *un objet par groupe*. Demander aux élèves de
classer les exercices de la feuille.
