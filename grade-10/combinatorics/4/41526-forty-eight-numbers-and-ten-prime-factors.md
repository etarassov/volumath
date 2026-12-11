---
id: "41526"
title: "Quarante-huit nombres et dix facteurs premiers"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [principe-des-tiroirs, nombres-premiers, paires, parite, carres]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79498 ; Московская математическая олимпиада, 49-я (1986), 9 класс, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=79498"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/79498.html"
---

## Statement

Le produit de $48$ entiers naturels a exactement $10$ diviseurs premiers différents. Montrer qu'on peut trouver, parmi ces $48$ nombres, quatre nombres dont le produit est un carré parfait.

## Hints

1. Pour un nombre, retenir seulement les nombres premiers qui apparaissent à une puissance impaire. Que vaut le produit de deux nombres qui donnent le même ensemble ?
2. Combien y a-t-il d'ensembles possibles de nombres premiers (parmi dix) ? Combien de paires de nombres a-t-on ?
3. Si deux paires de nombres ont le même ensemble de nombres premiers impairs, le produit des quatre est un carré. Et si les deux paires ont un nombre en commun ? Recommencer.

## Solution

**Un « ensemble de parité ».** Pour deux nombres $a$ et $b$, écrivons $ab = K^2 \times p_1 p_2 \cdots p_r$, où $K$ est un entier et $p_1, \ldots, p_r$ sont des nombres premiers *distincts* (ce sont ceux qui apparaissent à une puissance impaire dans $ab$). Notons $E(a, b) = \{p_1, \ldots, p_r\}$ ; c'est un ensemble de nombres premiers qui divisent le produit de tous les nombres. Il y a au plus $2^{10} = 1024$ ensembles possibles (y compris l'ensemble vide).

**Deux paires qui ont le même ensemble.** Si deux paires $(a, b)$ et $(c, d)$ ont le même ensemble $E$, alors $abcd = K^2 K'^2 \times (p_1 \cdots p_r)^2$ est un carré parfait.

**Étape 1.** Avec $48$ nombres, il y a $\frac{48 \times 47}{2} = 1128$ paires, et $1128 > 1024$ : deux paires différentes ont le même ensemble. 

- Si ces deux paires n'ont aucun nombre en commun, on a quatre nombres $a, b, c, d$ de produit carré : c'est fini.
- Sinon, elles ont un nombre en commun : ce sont $(a, b)$ et $(c, b)$, avec $a \neq c$. Le produit $abcb = b^2 \times ac$ est un carré parfait, et $b^2$ en est un aussi, donc $ac$ est un carré parfait. On dispose alors de **deux nombres $a$ et $c$ dont le produit est un carré**.

**Étape 2.** On retire $a$ et $c$. Il reste $46$ nombres, donc $\frac{46 \times 45}{2} = 1035 > 1024$ paires : encore deux paires différentes ont le même ensemble. Si elles sont disjointes, on a fini comme avant. Sinon, on obtient une deuxième paire $(a', c')$ de nombres dont le produit est un carré ; ces deux nombres ne sont pas $a$ ou $c$ (on les avait retirés).

**Conclusion.** Les nombres $a, c, a', c'$ sont quatre nombres différents, et $ac \times a'c'$ est un produit de deux carrés, donc un carré parfait.
