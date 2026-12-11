---
id: "41525"
title: "Douze personnes : deux, puis cinq autres"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [double-comptage, graphe, denombrement, raisonnement-par-l-absurde, paires]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79479 ; Московская математическая олимпиада, 48-я (1985), 9 класс, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=79479"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/79479.html"
---

## Statement

Dans un groupe de $12$ personnes, deux personnes sont soit amies, soit non amies. Montrer qu'on peut choisir deux personnes, puis, parmi les $10$ autres, cinq personnes telles que chacune de ces cinq soit amie avec les deux premières, ou n'en connaisse aucune des deux.

## Hints

1. Raisonner par l'absurde : supposer que pour tout choix de deux personnes $A$ et $B$, il y a au plus $4$ des dix autres qui sont « amies avec les deux ou aucune ». Que dire des autres ?
2. Pour $A$ et $B$ fixés, appeler « partagé » toute personne $C$ amie avec exactement un des deux. Combien y a-t-il de $C$ partagés ?
3. Compter de deux façons les triplets $(\{A, B\}, C)$ où $C$ est amie avec exactement un des deux : d'abord en fixant la paire, puis en fixant $C$.

## Solution

Raisonnons par l'absurde : supposons que, pour toute paire $\{A, B\}$, il y ait **au plus $4$** personnes parmi les $10$ autres qui sont amies avec les deux ou avec aucun des deux. Alors, parmi ces $10$ personnes, au moins $6$ sont amies avec *exactement un* de $A$ et $B$ ; on les appelle *partagées* pour la paire $\{A, B\}$.

**Premier comptage.** Comptons les couples (paire $\{A, B\}$, personne $C$ partagée pour cette paire). Il y a $\frac{12 \times 11}{2} = 66$ paires, et chacune a au moins $6$ personnes partagées. Le nombre $N$ de ces couples vérifie donc $N \geqslant 66 \times 6 = 396$.

**Second comptage.** Fixons maintenant une personne $C$, et supposons qu'elle ait $k$ amis parmi les $11$ autres. Les paires $\{A, B\}$ pour lesquelles $C$ est partagée sont celles qui comprennent un ami de $C$ et un non-ami : il y en a $k(11 - k)$. Le produit $k(11 - k)$ vaut au plus $5 \times 6 = 30$ (c'est le maximum de $k(11-k)$ pour $k$ entier, atteint pour $k = 5$ ou $6$). Il y a $12$ choix de $C$, donc $N \leqslant 12 \times 30 = 360$.

**Contradiction.** On aurait $396 \leqslant N \leqslant 360$, ce qui est impossible. L'hypothèse était fausse : on peut choisir deux personnes $A$ et $B$ et cinq autres personnes, chacune amie avec les deux ou aucune.
