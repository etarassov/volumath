---
id: "41185"
title: "Deux chiffres de somme 7 ou 13"
grade: 8
theme: arithmetic
difficulty: 2
duration_min: 15
tags: [ecriture-decimale, divisibilite]
adapted_from: null
see_also: ["41181"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Земляные элементали», листок «Десятичная запись числа» (А. А. Пронина)"
  reference: "mathcool-2026-08-18-desyatichnaya-zapis.pdf, задачи 00 (разобрана на доске) и 5"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-18-desyatichnaya-zapis.pdf"
---

## Statement

Les lettres $a$ et $b$ désignent des chiffres, et $a \neq 0$.

**a)** On suppose $a + b = 7$. Démontrer que le nombre $\overline{aba}$ est divisible par $7$.

**b)** On suppose encore $a + b = 7$. Démontrer que le nombre $\overline{aab0b}$ est divisible par $7$.

**c)** On suppose $a + b = 13$. Démontrer que le nombre $\overline{aaabb}$ est divisible par $13$.

## Hints

1. Écris chaque nombre comme une somme de puissances de $10$ : $\overline{aba} = 100a + 10b + a$.
2. Remplace $b$ par $7 - a$ (ou par $13 - a$).
3. Il reste à vérifier qu'un coefficient est divisible par $7$ (ou par $13$).

## Solution

On écrit chaque nombre à l'aide des puissances de $10$, puis on remplace $b$.

**a)** $\overline{aba} = 100a + 10b + a = 101a + 10b$. Avec $b = 7 - a$ :

$$101a + 70 - 10a = 91a + 70 = 7(13a + 10).$$

**b)** $\overline{aab0b} = 10000a + 1000a + 100b + b = 11000a + 101b$. Avec $b = 7 - a$ :

$$11000a + 707 - 101a = 10899a + 707 = 7(1557a + 101).$$

**c)** $\overline{aaabb} = 11100a + 11b$. Avec $b = 13 - a$ :

$$11100a + 143 - 11a = 11089a + 143 = 13(853a + 11).$$

Dans chaque cas, le nombre est un multiple de $7$ ou de $13$.

**Une autre façon pour a).** $\overline{aba} = 101a + 10b = 91a + 10(a + b) = 91a + 70$, et $91 = 7 \times 13$. Faire apparaître $a + b$ sans remplacer évite les calculs.
