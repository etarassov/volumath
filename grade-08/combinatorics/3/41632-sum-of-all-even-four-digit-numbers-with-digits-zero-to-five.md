---
id: "41632"
title: "La somme de tous les nombres pairs de quatre chiffres écrits avec 0, 1, 2, 3, 4, 5"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, principe-multiplicatif, chiffres, somme, symetrie]
adapted_from: null
see_also: ["41407"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 76510 ; Московская математическая олимпиада, 8-я, 1945, 7 и 8 классы, 2 тур, задача 1. La réponse du livre, 1 769 580, a été vérifiée par ordinateur"
  url: "https://problems.ru/view_problem_details_new.php?id=76510"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/76510.html"
---

## Statement

On dispose des six chiffres $0, 1, 2, 3, 4, 5$. Un même chiffre peut être utilisé plusieurs fois dans un nombre.

Calculer la somme de tous les nombres pairs de quatre chiffres que l'on peut écrire avec ces chiffres.

## Hints

1. Combien y a-t-il de tels nombres ? Pensez aux contraintes sur le premier et le dernier chiffre.
2. Au lieu d'additionner les nombres un par un, additionnez position par position : combien de fois le chiffre $3$ apparaît-il comme chiffre des centaines ?
3. Pour chaque position, la somme des chiffres qui y figurent se calcule avec le nombre de fois que chaque chiffre y apparaît.

## Solution

**Combien de nombres ?** Le premier chiffre est $1, 2, 3, 4$ ou $5$ ($5$ choix), les deux suivants sont libres
($6$ choix chacun), le dernier est pair, donc $0$, $2$ ou $4$ ($3$ choix). Il y a $5 \times 6 \times 6 \times 3 = 540$ nombres.

**Somme par position.**

- *Chiffre des milliers.* Chaque chiffre $d$ de $1$ à $5$ apparaît autant de fois, c'est-à-dire
  $6 \times 6 \times 3 = 108$ fois. La contribution est $(1+2+3+4+5) \times 108 \times 1\,000 = 15 \times 108\,000 = 1\,620\,000$.
- *Chiffre des centaines.* Chaque chiffre de $0$ à $5$ apparaît $5 \times 6 \times 3 = 90$ fois. La contribution est
  $(0+1+2+3+4+5) \times 90 \times 100 = 15 \times 9\,000 = 135\,000$.
- *Chiffre des dizaines.* De même, $15 \times 90 \times 10 = 13\,500$.
- *Chiffre des unités.* Les chiffres $0, 2, 4$ apparaissent chacun $5 \times 6 \times 6 = 180$ fois :
  $(0 + 2 + 4) \times 180 = 1\,080$.

**Total.** $1\,620\,000 + 135\,000 + 13\,500 + 1\,080 = 1\,769\,580$.

**La somme cherchée est $1\,769\,580$.**
