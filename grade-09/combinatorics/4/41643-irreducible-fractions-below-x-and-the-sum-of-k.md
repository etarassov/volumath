---
id: "41643"
title: "Les fractions irréductibles plus petites que x : une somme de 100 termes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [denombrement, bijection, double-comptage, pgcd, fractions]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78829 ; Московская математическая олимпиада, 35-я, 1972, 8 класс, 2 тур, задача 4. Le texte de problems.ru a perdu la condition « strictement inférieurs à x » (le texte se lit « tels que a et b ») ; elle est rétablie d'après l'exemple K(5/2) = 3 et la réponse 9801, confirmée par un calcul sur ordinateur"
  url: "https://problems.ru/view_problem_details_new.php?id=78829"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78829.html"
---

## Statement

Pour un nombre réel $x > 0$, on note $K(x)$ le nombre de fractions irréductibles $\frac{a}{b}$ dont le numérateur $a$ et le dénominateur $b$ sont des entiers naturels **strictement inférieurs à $x$**.

Par exemple $K\left(\frac{5}{2}\right) = 3$ : les fractions sont $\frac{1}{1}$, $\frac{2}{1}$ et $\frac{1}{2}$ (la fraction $\frac{2}{2}$ n'est pas irréductible).

Calculer la somme
$$K(100) + K\left(\frac{100}{2}\right) + K\left(\frac{100}{3}\right) + \cdots + K\left(\frac{100}{99}\right) + K\left(\frac{100}{100}\right).$$

## Hints

1. Calculez la somme pour $100$ remplacé par $3$ ou $4$, en listant les fractions.
2. Une même fraction irréductible apparaît dans plusieurs termes. Dans lesquels ?
3. Associez à chaque fraction irréductible $\frac{a}{b}$ comptée dans le terme $K\left(\frac{100}{l}\right)$ le couple $(la, lb)$.
4. Quels couples d'entiers obtient-on ainsi ?

## Solution

Le terme $K\left(\frac{100}{l}\right)$ compte les couples $(a, b)$ d'entiers premiers entre eux avec $a < \frac{100}{l}$ et $b < \frac{100}{l}$, c'est-à-dire $la < 100$ et $lb < 100$.

La somme compte donc les triplets $(l, a, b)$ avec $l \geq 1$, $a$ et $b$ premiers entre eux, $la \leq 99$ et $lb \leq 99$.

À un tel triplet, on associe le couple $(A, B) = (la, lb)$, dont les deux nombres sont entre $1$ et $99$.

- Réciproquement, soit $(A, B)$ un couple d'entiers entre $1$ et $99$. Notons $l = \mathrm{PGCD}(A, B)$ et $a = A/l$, $b = B/l$. Alors $a$ et $b$ sont premiers entre eux, et $(l, a, b)$ est un des triplets comptés.
- Et $l$ est forcément le PGCD de $A$ et $B$, car $\mathrm{PGCD}(la, lb) = l \cdot \mathrm{PGCD}(a, b) = l$ : il n'y a pas d'autre triplet qui donne $(A, B)$.

Ainsi les triplets comptés sont en correspondance un à un avec **tous** les couples $(A, B)$ d'entiers de $1$ à $99$. Il y en a $99 \times 99$.

**La somme vaut $99^2 = 9\,801$.**
