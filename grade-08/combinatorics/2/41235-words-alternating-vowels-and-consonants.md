---
id: "41235"
title: "Des mots où voyelles et consonnes alternent"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, principe-multiplicatif, mots, disjonction-de-cas]
adapted_from: null
see_also: ["41305"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60339 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2 «Комбинаторика», § 1 «Сложить или умножить?»"
  url: "https://problems.ru/view_problem_details_new.php?id=60339"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60339.html"
---

## Statement

Dans la langue d'une ancienne tribu, il y a $6$ voyelles et $8$ consonnes. Dans un mot, les
voyelles et les consonnes **alternent** toujours : jamais deux voyelles de suite, jamais deux
consonnes de suite.

Combien de mots de neuf lettres cette langue peut-elle contenir ? (Une lettre peut se répéter dans
un mot, et on ne se demande pas si le mot a un sens.)

## Hints

1. Si le mot commence par une voyelle, que sais-tu de chacune des neuf lettres : voyelle ou consonne ?
2. Combien de voyelles et combien de consonnes y a-t-il dans un mot de neuf lettres qui commence par une voyelle ? Et dans un mot qui commence par une consonne ?
3. Compte séparément les deux familles de mots, puis additionne.

## Solution

Il y a exactement deux sortes de mots, selon la première lettre.

**Mots qui commencent par une voyelle.** Les lettres sont alors, dans l'ordre :
voyelle, consonne, voyelle, consonne, …, voyelle. Sur neuf places, il y a $5$ voyelles
(places $1, 3, 5, 7, 9$) et $4$ consonnes (places $2, 4, 6, 8$). Chaque place se remplit
indépendamment des autres, donc le nombre de mots est
$$6^5 \times 8^4 = 7776 \times 4096 = 31\,850\,496 .$$

**Mots qui commencent par une consonne.** Cette fois il y a $5$ consonnes et $4$ voyelles :
$$8^5 \times 6^4 = 32\,768 \times 1296 = 42\,467\,328 .$$

Les deux familles n'ont aucun mot en commun, on additionne :
$$31\,850\,496 + 42\,467\,328 = 74\,317\,824 .$$

(On peut aussi factoriser : $6^4 \times 8^4 \times (6 + 8) = 48^4 \times 14$.)

**La langue peut contenir $14 \times 48^4 = 74\,317\,824$ mots de neuf lettres.**
