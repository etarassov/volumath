---
id: "41529"
title: "Un comité qui ne se répète jamais"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [parite, sous-ensembles, denombrement, puissances-de-deux, raisonnement-par-l-absurde]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98014 ; Турнир городов, 10-й турнир (1988/89), весенний тур, основной вариант, 9-10 класс, задача 4 (автор Фомин С.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98014"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98014.html"
---

## Statement

Un club compte $11$ membres. Il a un comité. À chaque réunion, on admet **un** membre au comité ou on en exclut **un**. Le comité doit toujours compter au moins $3$ personnes, et les statuts interdisent de revenir à une composition déjà utilisée auparavant.

Peut-il arriver qu'à un moment donné, toutes les compositions possibles du comité aient été utilisées ?

## Hints

1. Comment la parité du nombre de membres change-t-elle à chaque réunion ?
2. Si toutes les compositions ont été utilisées, une fois chacune, combien y en a-t-il de « paires » et de « impaires » ? Que dire de leur différence ?
3. Compter les compositions de taille paire et de taille impaire, avec $11$ membres, sans la contrainte « au moins $3$ ». Puis retirer les compositions trop petites.

## Solution

**Réponse : non.**

**Alternance.** À chaque réunion, le nombre de membres du comité change de $1$ : il passe de pair à impair, ou d'impair à pair. Si la suite des compositions successives utilise chaque composition possible exactement une fois, ces compositions sont alternativement de taille paire et de taille impaire. Le nombre de compositions de taille paire et celui des compositions de taille impaire diffèrent donc d'au plus $1$.

**Comptage sans contrainte.** Parmi les $2^{11}$ façons de choisir les membres du comité (y compris le comité vide), autant ont une taille paire que impaire : on associe à chaque choix celui obtenu en changeant l'appartenance du membre n° $1$, ce qui change la parité de la taille. Il y a donc $2^{10} = 1024$ comités de taille paire et $1024$ comités de taille impaire.

**Avec la contrainte « au moins $3$ ».** Il faut retirer les comités de taille $0$, $1$ ou $2$ :

- parmi les comités de taille paire : le comité vide (taille $0$) et les $\frac{11 \times 10}{2} = 55$ comités de taille $2$, soit $56$ comités à retirer, il en reste $1024 - 56 = 968$ ;
- parmi les comités de taille impaire : les $11$ comités de taille $1$, il en reste $1024 - 11 = 1013$.

**Conclusion.** Les nombres $968$ et $1013$ diffèrent de $45$, bien plus que $1$ : il est impossible d'utiliser toutes les compositions possibles.
