---
id: "41421"
title: "Neuf fruits en neuf jours"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, anagrammes, permutations, reformulation]
adapted_from: null
see_also: ["41422"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30349 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 3 «Комбинаторика-1», задача 40"
  url: "https://problems.ru/view_problem_details_new.php?id=30349"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30349.html"
---

## Statement

Une maman a $2$ pommes, $3$ poires et $4$ oranges. Pendant neuf jours de suite, elle donne chaque jour à son fils un des fruits qui restent. Les fruits d'une même sorte sont considérés comme identiques.

De combien de façons peut-elle le faire ?

## Hints

1. Une distribution, c'est un « mot » de $9$ lettres : P pour pomme, R pour poire, O pour orange.
2. Combien de mots si toutes les lettres étaient différentes ? Combien de fois chaque vrai mot est-il compté ?
3. Autre façon : choisis d'abord les $2$ jours des pommes, puis les $3$ jours des poires parmi les jours restants.

## Solution

Notons chaque distribution par le mot de $9$ lettres qui donne le fruit de chaque jour, avec $2$ lettres P (pomme), $3$ lettres R (poire) et $4$ lettres O (orange). On cherche le nombre de tels mots.

**Choix des jours.** On choisit les $2$ jours des pommes parmi $9$ : $\frac{9 \times 8}{2} = 36$ façons. Puis les $3$ jours des poires parmi les $7$ jours restants : $\frac{7 \times 6 \times 5}{6} = 35$ façons. Les $4$ jours restants sont ceux des oranges. Cela donne
$$36 \times 35 = 1260$$
distributions.

**Autre méthode.** Si les $9$ fruits étaient tous différents, il y aurait $9! = 362\,880$ ordres. Mais permuter les pommes entre elles ($2!$ façons), les poires entre elles ($3!$ façons) et les oranges entre elles ($4!$ façons) ne change pas la distribution. Chaque distribution est donc comptée $2! \times 3! \times 4! = 288$ fois, et
$$\frac{9!}{2! \cdot 3! \cdot 4!} = \frac{362\,880}{288} = 1260.$$

**La maman a $1260$ façons de distribuer les fruits.**

## Going further

C'est exactement le nombre d'anagrammes d'un mot de $9$ lettres formé de deux P, trois R et quatre O. Beaucoup de problèmes de dénombrement se ramènent à compter des mots.
