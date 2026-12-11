---
id: "41510"
title: "Deux diagonales d'un polygone se croisent-elles ?"
grade: 9
theme: probability-statistics
difficulty: 3
duration_min: 25
tags: [probabilite, denombrement, combinaisons, diagonales, polygone]
adapted_from: null
see_also: ["41404", "41532"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задачи 65769 et 65775, réunies ici ; Заочная олимпиада по теории вероятностей и статистике, 2016, тур 1, задачи 5 et 11"
  url: "https://problems.ru/view_problem_details_new.php?id=65769"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65769.html"
---

## Statement

On choisit au hasard deux diagonales distinctes d'un polygone convexe (toutes les paires de diagonales sont équiprobables). Quelle est la probabilité qu'elles se coupent à l'intérieur du polygone, c'est-à-dire en un point qui n'est pas un sommet ?

a) Le polygone est un hexagone.

b) Le polygone a $n$ sommets, $n \geqslant 4$.

## Hints

1. Combien un hexagone a-t-il de diagonales ? Combien de paires de diagonales ?
2. Deux diagonales qui se coupent à l'intérieur ont quatre extrémités distinctes. À l'inverse, quatre sommets étant donnés, combien de paires de diagonales qui se coupent forment-ils ?
3. Le nombre de paires qui se coupent est donc le nombre de choix de quatre sommets.

## Solution

**Le nombre de diagonales.** Chaque sommet est relié à $n - 3$ sommets par une diagonale (pas à lui-même ni à ses deux voisins). En comptant chaque diagonale une seule fois, un polygone à $n$ sommets a $\frac{n(n-3)}{2}$ diagonales. Pour $n = 6$ : $9$ diagonales.

**Paires de diagonales.** Avec $d$ diagonales, il y a $\frac{d(d-1)}{2}$ paires. Pour l'hexagone : $\frac{9 \times 8}{2} = 36$ paires.

**Paires qui se coupent.** Si deux diagonales se coupent à l'intérieur du polygone, leurs quatre extrémités sont quatre sommets distincts. Réciproquement, à quatre sommets donnés, le quadrilatère convexe qu'ils forment a deux diagonales, qui se coupent : c'est la seule paire de diagonales du polygone qui relie ces quatre sommets deux à deux de cette façon. Les paires de diagonales qui se coupent correspondent donc une à une aux choix de quatre sommets.

**a)** Pour l'hexagone, choisir $4$ sommets parmi $6$ revient à choisir les $2$ qu'on laisse : $\frac{6 \times 5}{2} = 15$. La probabilité est $\frac{15}{36} = \frac{5}{12}$.

**b)** Choisir $4$ sommets parmi $n$ : $\binom{n}{4}$ façons, que l'on peut écrire $\frac{n(n-1)(n-2)(n-3)}{24}$. Le nombre de paires de diagonales est $\frac{1}{2} \cdot \frac{n(n-3)}{2} \left( \frac{n(n-3)}{2} - 1 \right) = \frac{n(n-3)(n^2 - 3n - 2)}{8}$. La probabilité est donc
$$p = \frac{n(n-1)(n-2)(n-3)}{24} \times \frac{8}{n(n-3)(n^2 - 3n - 2)} = \frac{(n-1)(n-2)}{3(n^2 - 3n - 2)}.$$
On retrouve pour $n = 6$ : $\frac{5 \times 4}{3 \times 16} = \frac{5}{12}$.

## Going further

Quand $n$ devient très grand, cette probabilité tend vers $\frac{1}{3}$. Y a-t-il une explication directe, sans calcul ?
