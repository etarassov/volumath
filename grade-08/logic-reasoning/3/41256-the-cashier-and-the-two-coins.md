---
id: "41256"
title: "Le guichet du parc et les pièces de 3 et de 5"
grade: 8
theme: logic-reasoning
difficulty: 3
duration_min: 25
tags: [monnaie, algorithme, invariant, construction]
adapted_from: null
see_also: ["41214", "41215", "41255"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 103966 ; Кружок «ВМШ 57 школы», 7 класс, 2005/06, занятие «Монетки», задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=103966"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/103966.html"
---

## Statement

Dans un pays imaginaire, les seules pièces en circulation valent $3$ écus et $5$ écus. L'entrée du
parc coûte $4$ écus. Un matin, avant l'ouverture, $200$ visiteurs font la queue au guichet. Chacun
d'eux, ainsi que le caissier, a **exactement $22$ écus**, uniquement en pièces de $3$ et de $5$ écus.

Montrer que tous les visiteurs pourront acheter leur billet, l'un après l'autre dans l'ordre de la
file.

## Hints

1. De combien de façons peut-on former $22$ écus avec des pièces de $3$ et de $5$ ? Qu'a donc le caissier, et que possède chaque visiteur ?
2. Le premier visiteur peut payer $4$ écus en donnant $9$ et en recevant $5$. Avec quelles pièces ?
3. Cherche une façon de servir deux visiteurs de suite pour que le caissier se retrouve avec **plus** de pièces qu'avant.

## Solution

**Le contenu d'une bourse de $22$ écus.** On cherche $5a + 3b = 22$ en entiers positifs ou nuls.
Comme $22 - 5a$ doit être un multiple de $3$, on essaie $a = 0, 1, 2, 3, 4$ : seul $a = 2$ convient
(alors $b = 4$). Chaque visiteur, et le caissier, a donc **deux pièces de $5$ écus et quatre pièces
de $3$ écus**.

**Comment servir deux visiteurs de suite.** Notons $f$ et $t$ le nombre de pièces de $5$ et de $3$
écus du caissier avant le service du premier d'une paire de visiteurs.

- Le premier visiteur donne **trois pièces de $3$ écus** ($9$ écus) et reçoit **une pièce de $5$** : il a payé $9 - 5 = 4$ écus. Le caissier a maintenant $f - 1$ pièces de $5$ et $t + 3$ pièces de $3$. Il peut rendre la pièce de $5$ tant que $f \geq 1$.
- Le second visiteur donne **deux pièces de $5$ écus** ($10$ écus) et reçoit **deux pièces de $3$** : il a payé $10 - 6 = 4$ écus. Le caissier a alors $f + 1$ pièces de $5$ et $t + 1$ pièces de $3$. Il peut rendre deux pièces de $3$ car il en a au moins $t + 3 \geq 2$.

Après les deux visiteurs, le caissier a **une pièce de chaque sorte en plus** qu'avant. Au départ il
a $f = 2$ et $t = 4$. Après chaque paire, $f$ et $t$ augmentent de $1$ : la condition $f \geq 1$ reste donc
vraie pour chaque nouvelle paire.

**Conclusion.** Chaque visiteur possède bien les pièces utilisées (trois pièces de $3$ et deux pièces
de $5$, parmi ses quatre et ses deux). On sert les $200$ visiteurs par paires, soit $100$ paires,
en répétant le même procédé : tous peuvent acheter leur billet.
