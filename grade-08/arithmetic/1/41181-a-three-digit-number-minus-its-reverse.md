---
id: "41181"
title: "Un nombre de trois chiffres moins son renversé"
grade: 8
theme: arithmetic
difficulty: 1
duration_min: 10
tags: [ecriture-decimale, divisibilite]
adapted_from: null
see_also: ["41183", "41185", "41187"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Земляные элементали», листок «Десятичная запись числа» (А. А. Пронина)"
  reference: "mathcool-2026-08-18-desyatichnaya-zapis.pdf, задача 0 (разобрана на доске)"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-18-desyatichnaya-zapis.pdf"
---

## Statement

On prend un nombre de trois chiffres et on lui retranche le nombre écrit avec les mêmes chiffres dans l'ordre inverse. Par exemple, $742 - 247 = 495$.

Démontrer que le résultat est toujours divisible par $11$.

## Hints

1. Écris le nombre $\overline{abc}$ sous la forme $100a + 10b + c$. Comment s'écrit le nombre renversé $\overline{cba}$ ?
2. Calcule la différence : le chiffre $b$ disparaît.

## Solution

Notons $\overline{abc}$ le nombre de départ : $a$ est le chiffre des centaines, $b$ celui des dizaines, $c$ celui des unités. Alors

$$\overline{abc} = 100a + 10b + c \quad \text{et} \quad \overline{cba} = 100c + 10b + a.$$

La différence vaut

$$\overline{abc} - \overline{cba} = 99a - 99c = 99(a - c) = 11 \times 9(a - c).$$

C'est un multiple de $11$, et même de $99$. Avec l'exemple : $495 = 99 \times 5$, et $a - c = 7 - 2 = 5$.

## Going further

1. Que se passe-t-il avec un nombre de deux chiffres ? Avec un nombre de quatre chiffres ?
