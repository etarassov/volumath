---
id: "41784"
title: "Des un devant des zéros, avec un nombre pair ou impair de chiffres entre eux"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [invariant, paires, parite, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64517 ; Турнир городов, XXX турнир (2008/2009), весенний тур, базовый вариант, 10-11 класс, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=64517"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/64517.html"
---

## Statement

On écrit en ligne plusieurs chiffres, tous égaux à $0$ ou à $1$. On regarde toutes les paires de chiffres de cette ligne (pas seulement des voisins) dont le chiffre de gauche est un $1$ et le chiffre de droite est un $0$.

Soit $M$ le nombre de ces paires pour lesquelles il y a un nombre **pair** de chiffres entre le $1$ et le $0$, et $N$ le nombre de celles pour lesquelles il y a un nombre **impair** de chiffres entre eux.

Montrer que $M \geqslant N$.

## Hints

1. Calculez $M$ et $N$ pour la ligne $1\,0\,0\,1\,1\,0$, puis pour la ligne $1\,0\,1\,0$.
2. Que se passe-t-il pour la différence $M - N$ si on efface deux chiffres voisins égaux ?
3. Si on efface tant qu'on peut, on obtient une ligne où les chiffres alternent. Que valent $M$ et $N$ pour une telle ligne ?

## Solution

On va montrer que la différence $M - N$ ne change pas quand on **efface deux chiffres voisins égaux** (deux $1$ côte à côte, ou deux $0$ côte à côte), puis que, au bout du compte, $M - N \geqslant 0$.

Numérotons les positions de gauche à droite. Pour un $1$ à la position $p$ et un $0$ à la position $q > p$, il y a $q - p - 1$ chiffres entre eux : ce nombre est pair si $q - p$ est impair, et impair si $q - p$ est pair.

**Effacer deux chiffres voisins égaux ne change pas $M - N$.** Prenons deux $1$ voisins, aux positions $r$ et $r + 1$ (le cas de deux $0$ voisins est analogue).

- Une paire « $1$ puis $0$ » qui ne contient aucun des deux chiffres effacés garde son type. Si les deux chiffres effacés se trouvent entre le $1$ et le $0$ de la paire, le nombre de chiffres entre eux diminue de $2$, donc sa parité ne change pas ; sinon, il ne change pas.
- Les paires qui contiennent l'un des deux $1$ effacés : chacune est formée de l'un de ces $1$ et d'un $0$ situé à droite, en position $q > r + 1$. Les distances $q - r$ et $q - (r + 1)$ diffèrent de $1$, donc leurs parités sont opposées : parmi les deux paires $\{r, q\}$ et $\{r + 1, q\}$, l'une est comptée dans $M$ et l'autre dans $N$. Ensemble, elles contribuent $+1 - 1 = 0$ à $M - N$. Les effacer ne change donc pas $M - N$.

(Pour deux $0$ voisins en positions $r$ et $r+1$, on regarde de même les $1$ situés à gauche.)

On efface ainsi, un couple après l'autre, des chiffres voisins égaux, tant qu'il y en a. On arrive à une ligne (éventuellement vide) où les chiffres alternent : $1\,0\,1\,0\cdots$ ou $0\,1\,0\,1\cdots$. Dans une telle ligne, si un $1$ est à gauche d'un $0$, ils sont à des positions de parités différentes, donc le nombre de chiffres entre eux est pair : toutes les paires comptées sont « paires », et $N = 0$, donc $M - N = M \geqslant 0$.

Comme $M - N$ n'a pas changé au cours des effacements, on avait $M - N \geqslant 0$ au départ.

**Conclusion : $M \geqslant N$.**
