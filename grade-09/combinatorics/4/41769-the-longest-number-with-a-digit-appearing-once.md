---
id: "41769"
title: "Le plus long nombre dont chaque bloc a un chiffre unique"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [recurrence, maximum, chiffres, construction, puissances-de-deux]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67412 ; Турнир городов, 45-й турнир (2023/24), осенний тур, сложный вариант, 10-11 класс, задача 2 (автор А. Глебов)"
  url: "https://problems.ru/view_problem_details_new.php?id=67412"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/67412.html"
---

## Statement

Pour quel plus grand entier $N$ existe-t-il un nombre à $N$ chiffres (en écriture décimale) ayant la propriété suivante : dans **n'importe quel bloc de chiffres consécutifs** de son écriture (un seul chiffre compte aussi comme un bloc), il y a au moins un chiffre qui apparaît **exactement une fois** dans ce bloc ?

## Hints

1. Essayez avec un seul chiffre disponible, puis avec deux, puis avec trois : quelles sont les longueurs maximales ?
2. Dans un nombre « bon » de longueur maximale, regardez un chiffre qui n'apparaît qu'une fois dans le nombre entier. Que peut-on dire des deux morceaux situés de part et d'autre ?
3. Si $u_k$ est la longueur maximale avec $k$ chiffres différents, trouvez une relation entre $u_{k+1}$ et $u_k$.

## Solution

Appelons « bon » un nombre (ou une suite de chiffres, éventuellement commençant par $0$) dont tout bloc de chiffres consécutifs contient un chiffre apparaissant exactement une fois dans ce bloc.

**Avec $k$ chiffres différents, un bon nombre a au plus $2^k - 1$ chiffres.** Récurrence sur $k$.

- Pour $k = 1$ : si le nombre n'utilise qu'un chiffre, il ne peut pas le répéter (le bloc formé de deux chiffres égaux n'aurait aucun chiffre unique), donc il a au plus $1 = 2^1 - 1$ chiffre.
- Supposons le résultat vrai pour $k$ et considérons un bon nombre $X$ utilisant $k + 1$ chiffres différents. Le bloc formé de $X$ en entier contient un chiffre $a$ qui n'apparaît qu'une fois. À gauche de $a$ et à droite de $a$ se trouvent deux morceaux de $X$ : ce sont des bons nombres (tout bloc d'un bon nombre est bon), et chacun utilise au plus $k$ chiffres différents, puisque $a$ n'y figure pas. Chacun a donc au plus $2^k - 1$ chiffres, et $X$ en a au plus $(2^k - 1) + 1 + (2^k - 1) = 2^{k+1} - 1$.

Avec $10$ chiffres, un bon nombre a donc au plus $2^{10} - 1 = 1023$ chiffres.

**On peut atteindre $2^k - 1$.** Construisons une suite $X_k$ bonne qui utilise $k$ chiffres et a $2^k - 1$ chiffres. On prend $X_1 = 1$. Ensuite, si $X_k$ est construite et si $a$ est un chiffre qui n'y figure pas, on pose $X_{k+1} = X_k\, a\, X_k$ (on écrit $X_k$, puis $a$, puis encore $X_k$). Elle a $2(2^k - 1) + 1 = 2^{k+1} - 1$ chiffres. Elle est bonne : un bloc qui contient le chiffre $a$ central le contient exactement une fois ; un bloc qui ne le contient pas est un bloc de l'un des deux exemplaires de $X_k$, donc il est bon. Par exemple $X_2 = 101$, $X_3 = 1012101$, $X_4 = 101210131012101$.

On part de $X_1 = 1$, pour que le nombre ne commence pas par $0$, et on ajoute chaque fois un chiffre nouveau : avec $10$ chiffres, on obtient un nombre à $1023$ chiffres.

**Réponse : $N = 1023$.**
