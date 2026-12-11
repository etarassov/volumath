---
id: "41824"
title: "Tracer une figure en levant le crayon n − 1 fois"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, degre, chemin-eulerien, connexite, construction, parite]
adapted_from: null
see_also: ["41822", "41818"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30809 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 13, «Графы-2», задача 31"
  url: "https://problems.ru/view_problem_details_new.php?id=30809"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30809.html"
---

## Statement

Une figure est formée de points reliés par des traits (au plus un trait entre deux points), et l'on peut aller de n'importe quel point à n'importe quel autre en suivant les traits. Il y a exactement $2n$ points d'où part un nombre **impair** de traits, et tous les autres points ont un nombre pair de traits.

Montrer qu'on peut tracer toute la figure en levant le crayon exactement $n - 1$ fois, sans jamais repasser deux fois sur un même trait.

## Hints

1. Relie les $2n$ points « impairs » deux par deux avec de nouveaux traits provisoires. Que deviennent les nombres de traits en chaque point ?
2. Appuie-toi sur le théorème d'Euler.
3. Retire les nouveaux traits : en combien de morceaux le circuit se coupe-t-il ?

## Solution

> **Théorème d'Euler (admis ici, démontré dans l'exercice « Parcourir chaque route une fois »).** Dans un réseau **connexe** (on peut aller de n'importe quel carrefour à n'importe quel autre) où, à chaque carrefour, aboutit un nombre **pair** de routes, il existe un circuit fermé qui emprunte **chaque route exactement une fois**.

Partageons les $2n$ points impairs en $n$ paires, et relions chaque paire par un **nouveau trait provisoire** (si les deux points sont déjà reliés, on ajoute un second trait entre eux). En chaque point impair, le nombre de traits augmente de $1$ et devient pair ; les autres points n'ont pas changé. La figure est toujours connexe et tous ses points ont un nombre **pair** de traits.

D'après le théorème d'Euler, on peut parcourir la nouvelle figure par un circuit fermé qui passe exactement une fois par chaque trait. Effaçons maintenant les $n$ traits provisoires : le circuit (qui est une boucle) est coupé en $n$ morceaux. Chaque morceau est un trajet qu'on peut tracer d'un seul coup de crayon, sans repasser sur un trait. On trace le premier morceau, on lève le crayon pour le poser au début du deuxième, et ainsi de suite : on lève le crayon $n - 1$ fois.

**Conclusion :** le tracé est possible. De plus, on ne peut pas faire mieux : chaque tracé d'un seul tenant a au plus deux points impairs (son départ et son arrivée), donc il faut au moins $2n / 2 = n$ tracés, c'est-à-dire lever le crayon au moins $n - 1$ fois.
