---
id: "42018"
title: "Des jetons de deux couleurs, à dix ou quinze jetons d'écart"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, connexite, coloriage, maximum, raisonnement-par-l-absurde]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97787 ; Турнир городов, 4-й (1982/83), 1-й тур, 7-8 класс, задача 2 (folklore)"
  url: "https://problems.ru/view_problem_details_new.php?id=97787"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/97787.html"
---

## Statement

Plusieurs jetons de deux couleurs sont alignés (les deux couleurs apparaissent). On sait que deux jetons séparés par exactement $10$ jetons ou par exactement $15$ jetons sont toujours de la même couleur.

Quel est le plus grand nombre possible de jetons ?

## Hints

1. Numérotez les jetons de $1$ à $N$ de gauche à droite. Quels jetons sont forcés d'avoir la même couleur que le jeton $1$ ?
2. Deux jetons séparés par $10$ jetons ont des numéros qui diffèrent de $11$, et par $15$ jetons, de $16$.
3. Essayez de regrouper les numéros en « familles » de jetons de même couleur. Pour combien de jetons n'y a-t-il plus qu'une seule famille ?

## Solution

**Réponse : $25$ jetons.**

Numérotons les jetons de $1$ à $N$. Deux jetons séparés par $10$ jetons ont des numéros qui diffèrent de $11$, et deux jetons séparés par $15$ jetons, de $16$. La condition dit donc : **les jetons $i$ et $i + 11$ ont la même couleur, ainsi que les jetons $i$ et $i + 16$.** Appelons *voisins* deux tels jetons. Deux jetons que l'on peut joindre de voisin en voisin ont la même couleur.

*Avec $26$ jetons ou plus, c'est impossible.* Les jetons $1$ à $26$ sont tous joints de voisin en voisin :

- $10 - 21 - 5 - 16$ (différences $11, 16, 11$) ;
- $11 - 22 - 6 - 17 - 1 - 12 - 23 - 7 - 18 - 2 - 13 - 24 - 8 - 19 - 3 - 14 - 25 - 9 - 20 - 4 - 15$ (les différences valent alternativement $11$ et $16$) ;
- et enfin $26$ est voisin de $15$ (différence $11$) et de $10$ (différence $16$), ce qui relie les deux chaînes précédentes.

Les $26$ premiers jetons ont donc tous la même couleur. Si $N > 26$, le jeton $k > 26$ est le voisin du jeton $k - 11$ ; en avançant jeton après jeton, chacun a la couleur du jeton $k - 11$, donc la même couleur que les $26$ premiers. Alors tous les jetons ont la même couleur, ce qui contredit le fait que les deux couleurs apparaissent.

*Avec $25$ jetons, c'est possible.* Les voisins relient entre eux les jetons de la première chaîne ci-dessus ($10, 21, 5, 16$), et les $21$ autres jetons forment la seconde chaîne : aucun voisinage ne relie les deux chaînes (la liaison par $26$ n'existe pas). On colorie donc en rouge les jetons $5, 10, 16, 21$ et en bleu tous les autres : les jetons voisins sont toujours de la même couleur.

**Conclusion.** Le nombre maximum de jetons est $25$.
