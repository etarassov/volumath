---
id: "42011"
title: "Fermer une station de métro pour travaux"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [graphe, connexite, maximum, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["42005"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79244 (aussi 30793) ; Московская математическая олимпиада, 36-я (1973), 9 класс, 1 тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=79244"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/79244.html"
---

## Statement

Dans la ville $N$, on peut aller de n'importe quelle station de métro à n'importe quelle autre en suivant le réseau. Montrer qu'on peut fermer une station pour travaux, sans pouvoir passer par elle, de façon que l'on puisse toujours aller de n'importe laquelle des stations restantes à n'importe quelle autre.

## Hints

1. Choisissez une station $S$ quelconque. Parmi les stations, y en a-t-il une qui est « la plus éloignée » de $S$ ?
2. Si l'on ferme la station la plus éloignée, un trajet le plus court de $S$ vers une autre station peut-il passer par elle ?

## Solution

Choisissons une station $S$ quelconque. Pour une station $U$, notons $d(U)$ le nombre minimal de stations traversées pour aller de $S$ à $U$ (le trajet le plus court). Choisissons une station $T$ pour laquelle $d(T)$ est le plus grand possible : c'est « la station la plus éloignée de $S$ ». Si plusieurs stations conviennent, on en prend une. C'est possible car il n'y a qu'un nombre fini de stations. On ferme $T$.

*On peut encore aller de $S$ à toute autre station $U$ sans passer par $T$.* Prenons un trajet le plus court de $S$ à $U$. S'il passait par $T$, la partie de ce trajet jusqu'à $T$ aurait au moins $d(T)$ étapes, et il resterait au moins une étape pour aller de $T$ à $U$. Donc $d(U) > d(T)$, ce qui contredit le choix de $T$. Le trajet le plus court de $S$ à $U$ évite donc $T$.

*Conclusion.* Soient $U$ et $V$ deux stations restantes. On va de $U$ à $S$ puis de $S$ à $V$ en n'empruntant que des trajets qui évitent $T$. (Si $U$ ou $V$ est $S$, c'est encore plus simple.) Toutes les stations restantes sont donc encore reliées entre elles.

## Going further

On peut aussi raisonner avec un réseau « sans boucle » : en supprimant des liaisons une à une tant qu'il y a une boucle, on garde un réseau d'un seul morceau sans boucle, qui a une station en cul-de-sac. Fermer celle-là convient.
