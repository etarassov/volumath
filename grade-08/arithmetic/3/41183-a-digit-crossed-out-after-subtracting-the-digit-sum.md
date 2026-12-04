---
id: "41183"
title: "Un chiffre barré après avoir retranché la somme des chiffres"
grade: 8
theme: arithmetic
difficulty: 3
duration_min: 15
tags: [somme-des-chiffres, criteres-de-divisibilite, restes]
adapted_from: null
see_also: ["41181"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Земляные элементали», листок «Десятичная запись числа» (А. А. Пронина)"
  reference: "mathcool-2026-08-18-desyatichnaya-zapis.pdf, задача 3"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-18-desyatichnaya-zapis.pdf"
---

## Statement

D'un nombre entier, on retranche la somme de ses chiffres. Dans la différence obtenue, on barre un chiffre. La somme des chiffres qui restent vaut $131$.

Quel chiffre a-t-on barré ?

## Hints

1. Essaie sur des exemples : $57 - 12 = 45$, $1234 - 10 = 1224$. Que remarques-tu sur le résultat ?
2. Un nombre et la somme de ses chiffres ont le même reste dans la division par $9$.
3. La différence est donc un multiple de $9$, et la somme de ses chiffres aussi.

## Solution

**Réponse : le chiffre $4$.**

Soit $n$ le nombre et $S$ la somme de ses chiffres. Écrivons $n = \overline{a_k \ldots a_1 a_0}$ :

$$n - S = a_k(10^k - 1) + \cdots + a_1(10 - 1) + a_0(1 - 1).$$

Chaque nombre $10^j - 1$ s'écrit avec des $9$ ($9$, $99$, $999$...), donc il est divisible par $9$. La différence $D = n - S$ est donc un multiple de $9$.

Par le critère de divisibilité par $9$, la somme des chiffres de $D$ est aussi un multiple de $9$. Si $x$ est le chiffre barré, cette somme vaut $131 + x$.

Or $131 = 14 \times 9 + 5$. Pour que $131 + x$ soit un multiple de $9$, il faut $x + 5$ multiple de $9$, et comme $x$ est un chiffre entre $0$ et $9$, la seule possibilité est $x = 4$ (alors $131 + 4 = 135 = 15 \times 9$).

On a barré le chiffre $4$.
