---
id: "41187"
title: "Un nombre plus son renversé donne un carré"
grade: 8
theme: arithmetic
difficulty: 2
duration_min: 10
tags: [ecriture-decimale, carre-parfait]
adapted_from: null
see_also: ["41181", "4821"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Земляные элементали», листок «Десятичная запись числа» (А. А. Пронина)"
  reference: "mathcool-2026-08-18-desyatichnaya-zapis.pdf, задача 7"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-18-desyatichnaya-zapis.pdf"
---

## Statement

On ajoute à un nombre de deux chiffres le nombre écrit avec les mêmes chiffres dans l'ordre inverse, et on obtient un carré parfait.

Trouver tous les nombres de deux chiffres qui ont cette propriété.

## Hints

1. Écris le nombre $\overline{ab} = 10a + b$ et son renversé. Que vaut leur somme ?
2. La somme vaut $11(a + b)$. Pour qu'elle soit un carré, que doit valoir $a + b$ ?

## Solution

**Réponse : $29$, $38$, $47$, $56$, $65$, $74$, $83$ et $92$.**

Soit $\overline{ab} = 10a + b$, avec $a \geq 1$. Le nombre renversé vaut $10b + a$, et la somme

$$(10a + b) + (10b + a) = 11(a + b).$$

Le nombre $11$ est premier. Pour que $11(a + b)$ soit un carré, il faut que $11$ divise $a + b$ et que $(a + b) \div 11$ soit lui-même un carré. Comme $1 \leq a + b \leq 18$, la seule possibilité est $a + b = 11$, et la somme vaut alors $121 = 11^2$.

Les nombres de deux chiffres dont la somme des chiffres vaut $11$ sont $29$, $38$, $47$, $56$, $65$, $74$, $83$ et $92$.

(Si $b = 0$, le « renversé » est le nombre $a$, et la somme $11a$ n'est un carré pour aucun chiffre $a$ : ce cas ne change rien.)
