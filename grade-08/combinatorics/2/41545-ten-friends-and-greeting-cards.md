---
id: "41545"
title: "Dix amis et cinquante cartes de vœux"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [paires, principe-des-tiroirs, double-comptage, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["41522"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98031 ; Турнир городов, 11-й турнир (1989/90), осенний тур, тренировочный вариант, 10-11 класс, задача 1 ; Московская математическая регата 2010/11, 7 класс, задача 7.3.3"
  url: "https://problems.ru/view_problem_details_new.php?id=98031"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98031.html"
---

## Statement

Dix amis s'envoient des cartes de vœux pour les fêtes. Chacun d'eux envoie exactement cinq cartes, à cinq amis différents du groupe.

Démontrer qu'il y a deux amis qui se sont envoyé des cartes l'un à l'autre.

## Hints

1. Combien de cartes ont été envoyées en tout ?
2. Combien y a-t-il de paires d'amis dans le groupe ?
3. Si aucune paire n'échangeait de cartes dans les deux sens, combien de cartes au plus pourrait-il y avoir ?

## Solution

**Le nombre de cartes.** Chacun des $10$ amis envoie $5$ cartes, soit $10 \times 5 = 50$ cartes.

**Le nombre de paires.** Le nombre de paires d'amis est $10 \times 9 : 2 = 45$.

**Conclusion.** Chaque carte circule à l'intérieur d'une paire : de l'expéditeur au destinataire. Si dans chaque paire au plus une carte circulait, il y aurait au plus $45$ cartes. Or il y en a $50$. Il existe donc une paire dans laquelle deux cartes ont circulé. Comme un ami n'envoie pas deux cartes à la même personne, ces deux cartes vont en sens opposés : ces deux amis se sont envoyé des cartes l'un à l'autre.

**Réponse.** Il y a bien deux amis qui se sont envoyé des cartes mutuellement.

## Going further

Le même calcul donne mieux : chaque paire reçoit au plus $2$ cartes, et en notant $k$ le nombre de paires « réciproques », on a $50 \leq 45 + k$, donc il y a au moins $5$ telles paires.

Autre façon de voir : si personne n'échangeait de carte dans les deux sens, chaque ami ne pourrait recevoir de cartes que des $4$ amis à qui il n'a pas écrit. Il y aurait au plus $10 \times 4 = 40$ cartes reçues, alors que $50$ ont été envoyées.
