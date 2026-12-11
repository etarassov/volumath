---
id: "41761"
title: "Menteurs et sincères au colloque"
grade: 8
theme: logic-reasoning
difficulty: 3
duration_min: 25
tags: [paires, minimum, double-comptage, graphe]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67444 ; Московская математическая олимпиада, 2025 (88-я), 8 класс, задача 2 ; та же задача для 100 участников: 11 класс, задача 1 (problems.ru, задача 67459)"
  url: "https://problems.ru/view_problem_details_new.php?id=67444"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/67444.html"
---

## Statement

Un colloque réunit des **menteurs** (qui mentent toujours) et des **sincères** (qui disent toujours la vérité). Il y a au moins un menteur et au moins un sincère. Deux participants quelconques se connaissent ou ne se connaissent pas.

Chaque participant répond « oui » ou « non » à la question « Connaissez-vous cette personne ? », pour chacun des autres participants.

a) Il y a $12$ participants. Quel est le plus petit nombre de « oui » qu'on peut entendre ?

b) Même question avec $100$ participants.

## Hints

1. Prenez deux participants de même sorte (deux menteurs, ou deux sincères). Que répondent-ils l'un sur l'autre ?
2. Prenez maintenant un menteur et un sincère : combien de « oui » entend-on pour cette paire, qu'ils se connaissent ou non ?
3. S'il y a $k$ sincères, combien de paires « un sincère, un menteur » y a-t-il ? Pour quelle valeur de $k$ ce nombre est-il le plus petit ?

## Solution

Regardons ce que se disent deux participants $A$ et $B$.

- Deux sincères : s'ils se connaissent, les deux répondent « oui » (2 « oui ») ; sinon, deux « non ».
- Deux menteurs : s'ils se connaissent, les deux répondent « non » ; sinon, ils répondent tous les deux « oui ».
- Un sincère et un menteur : s'ils se connaissent, le sincère dit « oui » et le menteur « non » ; s'ils ne se connaissent pas, le sincère dit « non » et le menteur « oui ». Dans les deux cas, on entend **exactement un** « oui ».

On peut donc ne rien entendre pour les paires de même sorte (il suffit que tous les sincères s'ignorent et que tous les menteurs se connaissent), alors que chaque paire formée d'un sincère et d'un menteur contribue pour **exactement un** « oui », quoi qu'il arrive. Le nombre de « oui » est donc au moins égal au nombre de ces paires, et on peut l'atteindre exactement.

S'il y a $k$ sincères parmi $n$ participants, il y a $k(n-k)$ paires « un sincère, un menteur », avec $1 \leqslant k \leqslant n-1$.

**a) $n = 12$.** On cherche le minimum de $k(12-k)$ pour $k$ de $1$ à $11$ : $11, 20, 27, 32, 35, 36, 35, \ldots$. Le minimum est $11$, atteint pour $k = 1$ ou $k = 11$.

**b) $n = 100$.** Le nombre $k(100 - k)$ est le produit de deux nombres de somme fixe $100$ : il est le plus petit quand ces deux nombres sont le plus éloignés possible l'un de l'autre, c'est-à-dire pour $k = 1$ ou $k = 99$. Le minimum est $1 \times 99 = 99$ (si $2 \leqslant k \leqslant 98$, alors $k(100 - k) \geqslant 2 \times 98 = 196$ : pour s'en convaincre, $k(100-k) - 99 = (k-1)(99-k) \geqslant 0$).

**Réponses : a) $11$ ; b) $99$.**
