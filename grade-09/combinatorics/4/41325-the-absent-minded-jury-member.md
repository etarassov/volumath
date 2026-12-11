---
id: "41325"
title: "Le juré distrait et les douze places"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [denombrement, table-ronde, bijection, sous-ensembles, puissances-de-deux]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98419 ; Турнир городов, 1998/1999, осенний тур, основной вариант, 10–11 классы, задача 4 (автор Шаповалов А.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98419"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98419.html"
---

## Statement

Autour d'une table ronde, on a préparé $12$ places pour les membres d'un jury, avec le nom de
chacun sur sa place. Nicolas, arrivé le premier, s'est assis par distraction non pas à sa place,
mais à la place suivante dans le sens des aiguilles d'une montre.

Chaque juré arrivé ensuite s'asseyait à sa place si elle était libre ; sinon, il faisait le tour
de la table dans le sens des aiguilles d'une montre et s'asseyait à la première place libre.

La disposition finale dépend de l'ordre d'arrivée des jurés. Combien de dispositions finales
différentes peut-on obtenir ?

## Hints

1. Essaie avec $3$ puis $4$ jurés et fais la liste des dispositions.
2. Appelle **chanceux** un juré assis à sa propre place. Qui est forcément malchanceux ?
3. Montre que la disposition finale est entièrement déterminée par l'ensemble des jurés
   chanceux, et que presque n'importe quel ensemble est possible.

## Solution

Appelons **chanceux** un juré qui finit à sa propre place, et **malchanceux** les autres.
Nicolas est malchanceux, et le juré dont Nicolas a pris la place aussi.

**La disposition est déterminée par l'ensemble des malchanceux.** Numérotons les places de $0$
à $11$ dans le sens des aiguilles d'une montre, la place $0$ étant celle de Nicolas ; Nicolas
s'assied à la place $1$.

Suivons l'arrivée des jurés. Appelons **victime** un juré pas encore arrivé dont la place est
occupée par quelqu'un d'autre. Au départ, il y a une seule victime : le propriétaire de la place
$1$. Montrons qu'il y a toujours au plus une victime, et que la place $0$ reste libre tant qu'il
y en a une.

- Un juré qui n'est pas la victime trouve sa place libre et s'y assied : rien ne change.
- Quand la victime arrive, sa place est la plus avancée des places déjà occupées par quelqu'un
  d'autre que leur propriétaire (au début, c'est la place $1$). Elle tourne dans le sens des
  aiguilles d'une montre, passe devant des places occupées par leurs propriétaires et s'assied à
  la première place libre. Si c'est la place $0$, il n'y a plus de victime, et tous les jurés
  suivants s'assiéront à leur place. Sinon, le propriétaire de cette place n'est pas encore
  arrivé (s'il était arrivé, il se serait assis chez lui, sa place étant libre), et il devient
  la nouvelle victime, avec une place plus avancée que la précédente.

Les malchanceux sont donc Nicolas et les victimes successives. Leurs places se suivent autour de
la table, de la place $1$ jusqu'à la place $0$, et chaque victime s'assied à la place du
malchanceux suivant dans le sens des aiguilles d'une montre (la dernière victime à la place $0$).
Toutes les places entre deux places de malchanceux sont occupées par leurs propriétaires. Donc,
si l'on connaît l'ensemble des malchanceux, on connaît toute la disposition : chacun est à sa
place, sauf les malchanceux, qui sont chacun décalés jusqu'à la place du malchanceux suivant.

**Tous les ensembles possibles sont obtenus.** L'ensemble des malchanceux contient toujours Nicolas
et son voisin, et il peut contenir n'importe lesquels des $10$ autres jurés. En effet, choisissons
un ensemble $E$ parmi ces $10$ jurés, qui seront les malchanceux en plus des deux premiers. Faisons
entrer, après Nicolas, tous les jurés qui ne sont pas dans $E$ et ne sont pas le voisin : leurs
places sont libres, ils deviennent chanceux. Puis faisons entrer le voisin de Nicolas et les
jurés de $E$ dans l'ordre où leurs places se suivent autour de la table : chacun trouve sa place
prise par le précédent, et va s'asseoir à la place du suivant.

Le nombre de dispositions est donc le nombre de sous-ensembles d'un ensemble de $10$ jurés :

$$2^{10} = 1\,024.$$

**On peut obtenir $1\,024$ dispositions différentes.**
