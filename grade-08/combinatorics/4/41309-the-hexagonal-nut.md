---
id: "41309"
title: "Les écrous hexagonaux de trois couleurs"
grade: 8
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [denombrement, disjonction-de-cas, symetrie, coloriage]
adapted_from: null
see_also: ["41312"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35269 ; источник не указан (web-сайт)"
  url: "https://problems.ru/view_problem_details_new.php?id=35269"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35269.html"
---

## Statement

Un écrou a la forme d'un prisme droit à base hexagonale régulière : il a six faces latérales,
disposées en cercle. Chaque face latérale est peinte en blanc, en rouge ou en bleu, et deux faces
voisines sont toujours de couleurs différentes. On n'est pas obligé d'utiliser les trois
couleurs.

Deux écrous sont considérés comme identiques si l'on peut passer de l'un à l'autre en le
tournant ou en le retournant.

Combien y a-t-il d'écrous de coloriages différents ?

## Hints

1. Combien de faces de la même couleur peut-il y avoir au plus ?
2. Sépare les cas selon le nombre de faces de chaque couleur : $3 + 3$, $3 + 2 + 1$ ou
   $2 + 2 + 2$.
3. Dans le cas $2 + 2 + 2$, regarde si chaque face a la même couleur que la face opposée.

## Solution

Notons les faces dans l'ordre où elles se suivent autour de l'écrou. Deux faces de même couleur
ne sont jamais voisines, donc une couleur occupe **au plus trois faces** (trois faces sur six
non voisines deux à deux, ce sont une face sur deux). Les nombres de faces des trois couleurs
font $6$ en tout, avec au plus $3$ chacun : c'est $3 + 3 + 0$, $3 + 2 + 1$ ou $2 + 2 + 2$.

**Cas $3 + 3$ (deux couleurs seulement).** Les couleurs alternent : $1\,2\,1\,2\,1\,2$. Tout
est décidé par le choix des deux couleurs utilisées, soit $3$ choix (on laisse de côté le blanc,
le rouge ou le bleu). Échanger les deux couleurs revient à tourner l'écrou d'un cran. **$3$
écrous.**

**Cas $3 + 2 + 1$.** La couleur $1$ utilisée trois fois occupe une face sur deux. Les trois
autres faces reçoivent deux fois la couleur $2$ et une fois la couleur $3$, et elles ne sont pas
voisines entre elles, donc il n'y a plus de contrainte. En tournant l'écrou, on peut mettre la
face de couleur $3$ à une place fixée, et tout est alors déterminé : $1\,2\,1\,2\,1\,3$. Il
reste à choisir la couleur $1$ ($3$ choix) et la couleur $2$ ($2$ choix). **$6$ écrous.**

**Cas $2 + 2 + 2$.** Deux sous-cas.

- Chaque face a la même couleur que la face opposée : $1\,2\,3\,1\,2\,3$. En tournant et en
  retournant l'écrou, on obtient n'importe quel ordre des trois couleurs, donc il n'y a qu'**un
  seul écrou** de ce type.
- Deux faces opposées ont des couleurs différentes. Numérotons les faces $0$ à $5$ autour de
  l'écrou. Les deux faces d'une même couleur ne sont pas voisines, donc elles sont soit opposées
  (distance $3$), soit séparées par une face (distance $2$). Si deux couleurs avaient leurs
  faces opposées, la troisième aussi (les deux faces restantes seraient opposées), et on serait
  dans le sous-cas précédent. Si aucune couleur n'avait ses faces opposées, une couleur
  occuperait par exemple les faces $0$ et $2$ ; la face $1$ aurait une autre couleur, dont la
  deuxième face serait à distance $2$ de la face $1$, donc la face $3$ ou la face $5$, et les
  deux faces restantes ($4$ et $5$, ou $3$ et $4$) seraient voisines, ce qui est interdit.
  Il y a donc **exactement une** couleur, appelons-la $3$, dont les faces sont opposées :
  faces $0$ et $3$. Les faces $1$ et $2$ sont voisines, donc de couleurs $1$ et $2$ ; de même
  les faces $4$ et $5$. La couleur $1$ n'est pas en face d'elle-même, donc si elle est en
  face $1$, elle est aussi en face $5$ (et non en face $4$, opposée à la face $1$). On obtient le
  schéma $3\,1\,2\,3\,2\,1$, et l'autre choix ($3\,2\,1\,3\,1\,2$) en est le retourné. Seule
  compte la couleur des faces opposées : **$3$ écrous**.

Au total : $3 + 6 + 1 + 3 = 13$.

**Il y a $13$ écrous différents.**

## Going further

Pour vérifier le dernier sous-cas sans trop de soin, on peut aussi faire la liste : avec deux
faces de chaque couleur et des voisines toujours différentes, on écrit toutes les suites
commençant par la couleur $1$ et on regroupe celles qui se déduisent l'une de l'autre par
rotation ou retournement. On retrouve exactement les deux schémas $1\,2\,3\,1\,2\,3$ et
$1\,2\,3\,2\,1\,3$.
