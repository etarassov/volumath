---
id: "41186"
title: "Tous les nombres de deux chiffres avec trois chiffres donnés"
grade: 8
theme: arithmetic
difficulty: 2
duration_min: 15
tags: [ecriture-decimale, somme]
adapted_from: null
see_also: ["7401"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Земляные элементали», листок «Десятичная запись числа» (А. А. Пронина)"
  reference: "mathcool-2026-08-18-desyatichnaya-zapis.pdf, задача 6"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-18-desyatichnaya-zapis.pdf"
---

## Statement

Vincent a choisi trois chiffres différents, aucun n'étant nul. Paul a écrit tous les nombres de deux chiffres qui n'utilisent que ces chiffres-là. La somme des nombres écrits par Paul vaut $231$.

Quels chiffres Vincent a-t-il choisis ?

## Hints

1. Combien de nombres Paul a-t-il écrits ? Pense aux nombres comme $11$, dont les deux chiffres sont les mêmes.
2. Combien de fois chaque chiffre apparaît-il au rang des dizaines ? Au rang des unités ?
3. Exprime la somme à l'aide de $a + b + c$.

## Solution

**Réponse : $1$, $2$ et $4$.**

Notons $a$, $b$, $c$ les trois chiffres. Un nombre de deux chiffres « qui n'utilise que ces chiffres » a son chiffre des dizaines et son chiffre des unités parmi $a$, $b$, $c$, éventuellement égaux : il y en a $3 \times 3 = 9$.

Chaque chiffre est au rang des dizaines dans $3$ de ces nombres, et au rang des unités dans $3$ autres. La somme vaut donc

$$3 \times 10(a + b + c) + 3(a + b + c) = 33(a + b + c).$$

On a $33(a + b + c) = 231$, donc $a + b + c = 7$. Trois chiffres différents et non nuls de somme $7$ : le plus petit possible est $1 + 2 + 3 = 6$, et pour atteindre $7$ il faut remplacer le $3$ par un $4$. C'est la seule possibilité : $1$, $2$ et $4$.

Vérification : $11 + 12 + 14 + 21 + 22 + 24 + 41 + 42 + 44 = 231$.

**Remarque.** Si Paul n'avait écrit que des nombres à deux chiffres différents, il y en aurait $6$ et leur somme serait $22(a + b + c)$, qui ne peut pas valoir $231$ car $231$ est impair. C'est ce qui oblige à compter aussi $11$, $22$, $44$.
