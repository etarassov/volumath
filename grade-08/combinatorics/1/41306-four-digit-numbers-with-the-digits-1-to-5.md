---
id: "41306"
title: "Des nombres de quatre chiffres avec 1, 2, 3, 4, 5"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 15
tags: [denombrement, principe-multiplicatif, chiffres]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60421 ; Алфутова Н.Б., Устинов А.В. «Алгебра и теория чисел», МЦНМО, 2002, задача 02.087"
  url: "https://problems.ru/view_problem_details_new.php?id=60421"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60421.html"
---

## Statement

On écrit des nombres de quatre chiffres en n'utilisant que les chiffres $1$, $2$, $3$, $4$ et
$5$. Combien peut-on en écrire :

a) si aucun chiffre n'est utilisé plus d'une fois ?

b) si l'on a le droit de répéter les chiffres ?

c) si le nombre doit être impair et qu'aucun chiffre n'est répété ?

## Hints

1. Remplis les quatre positions l'une après l'autre et compte les choix à chaque étape.
2. En a), le nombre de choix diminue à chaque position ; en b), il reste le même.
3. En c), la contrainte porte sur le chiffre des unités : commence par lui.

## Solution

**a)** Le chiffre des milliers peut être n'importe lequel des $5$ chiffres. Celui des centaines
doit être différent : $4$ choix. Puis $3$ choix pour les dizaines et $2$ pour les unités :

$$5 \times 4 \times 3 \times 2 = 120.$$

**b)** Chaque position peut recevoir n'importe lequel des $5$ chiffres :

$$5 \times 5 \times 5 \times 5 = 5^4 = 625.$$

**c)** Le nombre est impair si son chiffre des unités l'est : on le choisit **en premier**,
parmi $1$, $3$, $5$, soit $3$ choix. Il reste alors $4$ chiffres pour les milliers, puis $3$
pour les centaines, puis $2$ pour les dizaines :

$$3 \times 4 \times 3 \times 2 = 72.$$

Si l'on commençait par les milliers, le nombre de choix pour les unités dépendrait de ce qu'on a
déjà utilisé (des chiffres impairs ou non), et le simple produit ne marcherait plus. D'où
l'intérêt de traiter d'abord la position soumise à une contrainte.

**Réponses : a) $120$ ; b) $625$ ; c) $72$.**
