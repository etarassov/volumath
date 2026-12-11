---
id: "41259"
title: "Les façons d'écrire n comme une somme, l'ordre comptant"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, composition, puissances-de-deux, reformulation, bijection]
adapted_from: null
see_also: ["41236", "41263"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61511 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 11 «Последовательности и ряды», § 3 «Производящие функции»"
  url: "https://problems.ru/view_problem_details_new.php?id=61511"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61511.html"
---

## Statement

On écrit un entier $n \geq 2$ comme une somme d'au moins **deux** entiers strictement positifs. Deux
écritures qui ne diffèrent que par l'ordre des termes sont considérées comme **différentes**.
Par exemple, pour $n = 4$ : $4 = 1 + 3 = 3 + 1 = 2 + 2 = 1 + 1 + 2 = 1 + 2 + 1 = 2 + 1 + 1 =
1 + 1 + 1 + 1$, soit $7$ écritures.

Montrer que $n$ s'écrit de $2^{n-1} - 1$ façons de cette manière.

## Hints

1. Écris $n$ comme une rangée de $n$ jetons. Que fait-on pour séparer les termes d'une somme ?
2. Entre deux jetons voisins, on peut mettre une barre, ou non. Combien d'endroits possibles ? Combien de choix en tout ?
3. Quelle écriture correspond au cas où l'on ne met aucune barre ?

## Solution

Alignons $n$ jetons. Il y a $n - 1$ espaces entre deux jetons voisins. Dans chacun, on peut **placer
une barre** ou **ne pas en placer**. Les barres découpent la rangée en paquets de jetons
consécutifs, dont les tailles forment une écriture de $n$ comme somme d'entiers strictement
positifs, dans l'ordre.

Par exemple pour $n = 4$, des barres dans les espaces $1$ et $3$ donnent $1 + 2 + 1$.

Réciproquement, une écriture ordonnée de $n$ détermine les espaces où l'on a mis une barre. On
a donc une correspondance entre les écritures de $n$ et les choix « barre ou pas barre » dans chacun
des $n - 1$ espaces. Le principe multiplicatif donne
$$\underbrace{2 \times 2 \times \cdots \times 2}_{n - 1 \text{ fois}} = 2^{n-1}$$
écritures.

Mais ce décompte contient l'écriture « sans barre », c'est-à-dire $n$ lui-même, qui n'est pas une
somme d'au moins deux termes. On la retire :
$$2^{n-1} - 1 .$$

**Il y a bien $2^{n-1} - 1$ écritures de $n$ comme somme ordonnée d'au moins deux entiers
strictement positifs.**

*Vérification.* Pour $n = 4$ : $2^3 - 1 = 7$, ce qu'on a énuméré.

## Going further

Avec exactement trois termes, on retrouve le nombre de la question de l'exercice 41236. Pour
combien d'écritures (barre ou pas) en a-t-on exactement $k$ ?
