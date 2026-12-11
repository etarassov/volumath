---
title: "Combinatoire : compter malin"
group: "Groupe 1 : 4e et 3e"
date: 2026-12-12
blocks:
  1:
    title: "Compter par étapes"
    exercises: ["41626", "41234"]
  2:
    title: "Le complémentaire"
    exercises: ["41569", "41237"]
  3:
    title: "L'ordre compte-t-il ? Choisir deux parmi n"
    exercises: ["41548", "41403", "41404", "41540"]
  4:
    title: "Même problème, autre habit"
    exercises: ["41633"]
  5:
    title: "Pour aller plus loin"
    exercises: ["41240", "0155", "41445", "41447", "41448"]
---

## Overview

**Le but de la séance.** Faire le tour des outils de base du dénombrement, avec des exercices
courts, puis montrer qu'un problème difficile devient facile quand on le reconnaît sous un
autre habit. Les élèves connaissent déjà le principe multiplicatif et le principe additif. Ils
n'ont pas encore vu $\binom{n}{k}$ : il est introduit au tableau dans la partie 3, à partir de
l'exercice du « petit-déjeuner, déjeuner, dîner ».

**Organisation.** Cinq parties. Les quatre premières sont pour tout le monde : neuf exercices, courts, du plus facile au plus difficile. La cinquième est un tampon pour ceux qui avancent
vite : cinq exercices (les numéros 10 à 14) qui montent en difficulté, les deux derniers étant
vraiment durs. Il n'est pas nécessaire de les faire tous : mieux vaut un exercice bien compris
qu'un survol. Une partie commence par un rappel au tableau, puis les élèves cherchent.

**Les outils de la séance.**

1. *Compter par étapes* : un choix après l'autre, on multiplie. On commence par la case qui
   pose problème (un premier chiffre qui ne peut pas être $0$, par exemple).
2. *Passer au complémentaire* : pour « au moins un », on compte tous les cas, puis ceux qui ne
   conviennent pas, et on soustrait.
3. *Compter avec l'ordre, puis diviser* : si l'ordre ne compte pas, on compte d'abord avec
   l'ordre et on divise par le nombre d'ordres possibles. C'est l'origine de $n(n-1)/2$ et de
   $\binom{n}{k}$.
4. *Reconnaître un problème connu* : chemins, mots, parties d'un ensemble, paires. C'est le
   fil rouge de la séance, voir plus bas.

**Le fil rouge : le même problème sous des habits différents.** Plusieurs exercices de la
feuille ont la même solution. Ne pas le dire d'avance. Après chaque partie concernée, poser la
question « qu'ont en commun ces exercices ? » et laisser les élèves trouver. Les quatre
familles de la séance :

- **Les paires** : choisir deux objets parmi $n$, sans ordre. Les exercices 6 (segments), 7 (diagonales), 8 (dominos), et le 5 b) (trois prisonniers, mais le principe est le même). Réponse commune : $\dfrac{n(n-1)}{2}$.
- **Les parties d'un ensemble** : chaque élément est « pris » ou « laissé ». Les exercices 9 b) (descendre un escalier), 12 a) (la tour sur la bande) : $2^{\text{nombre d'éléments}}$.
- **Les chemins** : les exercices 11 (grille), 12 b) (la tour en sept coups). Un chemin est une
  suite de pas ; on choisit quels pas sont des « montées ».
- **Un objet par groupe interdit** : les exercices 13 (cadenas) et 14 (questions). On associe
  à chaque groupe de personnes un cadenas, ou une question.

**Pas de division sans raison.** Chaque fois qu'on divise, faire dire aux élèves pourquoi :
chaque résultat est compté exactement le même nombre de fois.

## Block 1

**À écrire au tableau : le principe multiplicatif.** Si on fait un premier choix de $a$ façons,
puis un deuxième choix de $b$ façons *quel que soit le premier*, il y a $a \times b$ façons en
tout. Deux exemples à faire ensemble : les mots de deux lettres avec un alphabet de trois
lettres (on peut les écrire tous, $9$) et les mots de deux lettres sans répéter une lettre ($6$).

**Les exercices.**

- Le 1 se fait en une ligne. Le chiffre $0$ n'est pas impair : il n'y a donc rien à exclure,
  contrairement à l'exercice suivant. Réponse : $5^4 = 625$.
- Le 2 : un palindrome est décidé par ses trois premiers chiffres. Le premier ne peut pas
  être $0$. Réponse : $9 \times 10 \times 10 = 900$. Idée à faire retenir : on compte les
  choix **libres**, le reste est imposé.

## Block 2

**À écrire au tableau : le complémentaire.** « Au moins un » est souvent plus facile à compter
par le contraire : « aucun ». On écrit

$$\text{nombre de cas qui conviennent} = \text{nombre de cas possibles} - \text{nombre de cas qui ne conviennent pas}.$$

Faire remarquer que le contraire de « au moins un six » est « aucun six », et non pas « un seul
six ». Les élèves se trompent presque toujours là-dessus.

**Les exercices.**

- Le 3 : $6^3 - 5^3 = 216 - 125 = 91$. Les élèves qui énumèrent par cas (un six, deux six, trois
  six) trouvent aussi $91$ : le laisser faire, puis comparer les deux méthodes, la seconde est
  plus courte.
- Le 4 : $90\,000 - 8 \times 9^4 = 37\,512$. Le piège est le premier chiffre : pour « aucun $8$ », il
  a huit choix possibles ($1$ à $9$ sauf $8$), pas neuf.

## Block 3

**À écrire au tableau : compter avec l'ordre, puis diviser.** Faire l'exercice 5 a) en commun :
trois prisonniers pour trois repas différents, $25 \times 24 \times 23 = 13\,800$. Puis
la question b) : on libère trois prisonniers, l'ordre ne compte plus. Un même groupe de trois
a été compté $3 \times 2 \times 1 = 6$ fois (le nombre de façons de les ranger), donc

$$\frac{25 \times 24 \times 23}{3 \times 2 \times 1} = 2\,300.$$

On note ce nombre $\binom{25}{3}$ (« 3 parmi 25 »). De même, choisir deux objets parmi $n$ sans
ordre : $\binom{n}{2} = \dfrac{n(n-1)}{2}$. Le laisser en réserve pour la suite.

**Les exercices.**

- Le 5 a) et b) : $13\,800$ et $2\,300$.
- Le 6 : $\dfrac{n(n-1)}{2}$, avec $15$ pour $n = 6$. Deux façons de l'expliquer : on divise
  par deux les $n(n-1)$ segments « orientés » ; ou on compte les poignées de main entre $n$
  personnes.
- Le 7 : $\dfrac{k(k-3)}{2}$, soit $35$ pour $k = 10$. On retire les $k$ côtés des $\dfrac{k(k-1)}{2}$
  segments. Les deux méthodes (chaque sommet envoie $k - 3$ diagonales, puis on divise par deux)
  donnent le même résultat.
- Le 8 : $13 + 78 = 91$ dominos : $13$ doubles et $\dfrac{13 \times 12}{2} = 78$ dominos à moitiés
  différentes. C'est la même formule que le 6 et le 7.

**Débrief à faire à la fin de la partie : « qu'ont en commun les exercices 5 b), 6, 7, 8 ? »**
Laisser les élèves répondre. Il faut arriver à : dans chaque cas, on choisit des objets (un
groupe de trois prisonniers, deux points, deux sommets, deux nombres de $0$ à $12$) **sans
ordre**, et on compte d'abord avec l'ordre avant de diviser. D'autres exemples à demander aux
élèves : les poignées de main, les matchs d'un tournoi où tout le monde joue contre tout le
monde, les droites passant par deux points parmi vingt (exercice 13031 de la base).

## Block 4

**À écrire au tableau : le même escalier, deux questions.** L'exercice 9 a) est classique :
on note $u_n$ le nombre de façons de monter $n$ marches avec des sauts de une ou deux marches.
Le dernier saut part de la marche $n - 1$ ou de la marche $n - 2$, donc
$u_n = u_{n-1} + u_{n-2}$ : $1, 2, 3, 5, 8, 13, 21, 34, 55, 89$.

**L'exercice.**

- Le 9 a) : $89$. Pour la question b), les élèves essaient de nouveau une récurrence : les
  laisser chercher un peu, puis demander de combien de façons chaque marche peut être traitée.
  En descente, chaque marche est soit « utilisée », soit « sautée », et ces choix sont libres :
  $2^9 = 512$. Les élèves qui trouvent une formule en $2^n$ par récurrence ($v_n = 2 v_{n-1}$)
  ont aussi raison.
- Le message : **un même escalier, deux questions, deux modèles.** La question a) est une
  suite de sauts, la question b) est le choix d'une partie de l'ensemble des marches. Il faut
  se demander à chaque fois de quel problème connu on est proche.
- Garder cette idée de « partie d'un ensemble » pour l'exercice 12 a), où la même chose revient
  sur une bande de cases.

## Block 5

**Ces exercices sont un tampon.** Les élèves qui ont fini la partie 4 y passent dans l'ordre.
Les 10 et 11 sont accessibles à presque tous, les 13 et 14 sont difficiles.

- Le 10 : $28!$ files au total, et les files où Pierre et Paul sont voisins se comptent en les
  « collant » : $27! \times 2$. Réponse : $28! - 2 \times 27! = 26 \times 27!$. Les élèves qui
  insèrent Paul dans une file de $27$ trouvent le même résultat : $26$ places possibles pour
  Paul, car deux places sont interdites.
- Le 11 : $495$. Un chemin est une suite de $12$ pas, dont $4$ sont des montées. On choisit
  lesquels : $\dfrac{12 \times 11 \times 10 \times 9}{4!} = 495$, c'est-à-dire $\binom{12}{4}$. C'est
  le même raisonnement que dans la partie 3.
- Le 12 a) : $2^{28}$, parce que chaque case intermédiaire est visitée ou non (même modèle que
  l'exercice 9 b)). Le 12 b) : $6$ cases intermédiaires parmi $28$, soit $\binom{28}{6} = 376\,740$.
  À faire remarquer : c'est le même modèle que le 11 (choisir quels pas sont de telle sorte).
- Le 13 et le 14 sont **le même problème**. Dans le 13, un cadenas par groupe de $5$ membres
  (qui n'ont pas la clé) ; dans le 14, une question par groupe de $4$ personnes (qui l'ont
  ratée). Réponses : $\binom{9}{5} = 126$ cadenas et $504$ clés ; $\binom{10}{4} = 210$ questions.
  Ne les faire corriger l'un à côté de l'autre que si le temps le permet : le « déclic » est
  de voir que le 14 est le 13 avec d'autres nombres.

**Débrief final, si le temps le permet.** Au tableau, quatre colonnes : *paires*, *parties*,
*chemins*, *un objet par groupe*. Demander aux élèves de classer les exercices de la feuille.
