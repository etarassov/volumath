---
id: "41624"
title: "La moitié des parties, trois à trois sécantes"
grade: 11
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [sous-ensembles, complementaire, appariement, ensembles, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73560 ; журнал «Квант», 1970, № 5, задача М25. L'hypothèse n ≥ 3 est ajoutée : pour n = 2 l'énoncé est faux, par exemple avec les parties {1} et {2}"
  url: "https://problems.ru/view_problem_details_new.php?id=73560"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/73560.html"
---

## Statement

Soit $n \geq 3$ et $E$ un ensemble à $n$ éléments. On a choisi $2^{n-1}$ parties de $E$, deux à
deux distinctes (c'est-à-dire la moitié de toutes les parties de $E$), de sorte que **trois
quelconques** d'entre elles aient toujours au moins un élément commun.

Montrer que toutes les parties choisies ont un élément commun.

## Hints

1. Commence par montrer que deux parties choisies quelconques ont un élément commun.
2. Range les $2^n$ parties de $E$ en paires {partie, complémentaire}. Combien de parties choisies
   au plus dans chaque paire ? Qu'en déduire ?
3. Montre que si $B$ et $C$ sont choisies, alors $B \cap C$ est choisie aussi.

## Solution

Notons $\overline{B}$ le complémentaire d'une partie $B$ dans $E$. Comme $n \geq 3$, on a choisi
au moins $4$ parties.

**Deux parties choisies se rencontrent.** Soient $B$ et $C$ deux parties choisies différentes.
Prenons une troisième partie choisie $D$ : comme $B \cap C \cap D$ n'est pas vide, $B \cap C$ non
plus. En particulier, la partie vide n'est pas choisie.

**Une partie sur deux.** Les $2^n$ parties de $E$ se rangent en $2^{n-1}$ paires
$\{B, \overline{B}\}$. Une partie et son complémentaire n'ont aucun élément commun, donc on ne les
a pas choisies toutes les deux. On a choisi $2^{n-1}$ parties, au plus une par paire : on en a
donc choisi **exactement une dans chaque paire**.

**Les parties choisies sont stables par intersection.** Soient $B$ et $C$ choisies, distinctes, et
$D = B \cap C$. Supposons $D$ non choisie. Alors son complémentaire $\overline{D}$ est choisi.
Il est différent de $B$ : sinon $B \cap D = \varnothing$, c'est-à-dire $B \cap C = \varnothing$, ce
qui est faux. De même $\overline{D} \neq C$. Les trois parties $B$, $C$ et $\overline{D}$ sont donc
choisies et distinctes, et

$$B \cap C \cap \overline{D} = D \cap \overline{D} = \varnothing ,$$

ce qui contredit l'hypothèse. Donc $B \cap C$ est choisie.

**Conclusion.** En répétant ce résultat, l'intersection de deux, puis de trois, puis de toutes les
parties choisies est encore une partie choisie. Comme la partie vide n'est pas choisie, cette
intersection n'est pas vide : **toutes les parties choisies ont un élément commun.**

## Going further

La famille de toutes les parties qui contiennent un élément fixé $a$ a exactement $2^{n-1}$
parties, et deux quelconques se rencontrent. Peut-on remplacer « trois quelconques » par « deux
quelconques » dans l'énoncé ? Chercher un contre-exemple avec $n = 3$.
