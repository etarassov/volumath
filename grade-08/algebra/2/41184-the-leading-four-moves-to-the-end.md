---
id: "41184"
title: "Le 4 qui passe à la fin"
grade: 8
theme: algebra
difficulty: 2
duration_min: 15
tags: [ecriture-decimale, mise-en-equation]
adapted_from: null
see_also: ["41182", "0181"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Земляные элементали», листок «Десятичная запись числа» (А. А. Пронина)"
  reference: "mathcool-2026-08-18-desyatichnaya-zapis.pdf, задача 4"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-18-desyatichnaya-zapis.pdf"
---

## Statement

Un nombre de trois chiffres commence par le chiffre $4$. Si on déplace ce $4$ à la fin du nombre, sans changer l'ordre des deux autres chiffres, on obtient un nombre égal aux trois quarts du nombre de départ.

Trouver le nombre de départ.

## Hints

1. Appelle $x$ le nombre formé par les deux derniers chiffres. Comment s'écrit le nombre de départ en fonction de $x$ ? Et le nouveau nombre ?
2. Le nombre de départ vaut $400 + x$, le nouveau vaut $10x + 4$.

## Solution

**Réponse : $432$.**

Soit $x$ le nombre (entre $0$ et $99$) formé par les deux derniers chiffres. Le nombre de départ vaut $400 + x$. Après le déplacement, $x$ occupe les centaines et les dizaines, et le $4$ les unités : le nouveau nombre vaut $10x + 4$.

On veut $10x + 4 = \frac{3}{4}(400 + x)$. En multipliant par $4$ :

$$40x + 16 = 1200 + 3x, \quad \text{donc} \quad 37x = 1184 \quad \text{et} \quad x = 32.$$

Vérification : $324 = \frac{3}{4} \times 432$, car $432 \div 4 = 108$ et $3 \times 108 = 324$.
