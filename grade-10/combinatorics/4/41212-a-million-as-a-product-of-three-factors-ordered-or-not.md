---
id: "41212"
title: "Un million en produit de trois facteurs, avec ou sans ordre"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [denombrement, decomposition-en-facteurs-premiers, symetrie, disjonction-de-cas]
adapted_from: null
see_also: ["41211"]
same_as: ["13214"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30732 ; Московская математическая олимпиада, 1936, 2-й тур, задача 4 (пункт б) ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 46 (пункт а)"
  url: "https://problems.ru/view_problem_details_new.php?id=30732"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30732.html"
---

## Statement

On veut écrire $1\,000\,000$ comme un produit de trois entiers strictement positifs.

1. Combien y a-t-il d'écritures si l'on tient compte de l'ordre des facteurs ($1 \times 10 \times 100\,000$ et $10 \times 1 \times 100\,000$ sont alors différentes) ?
2. Combien y en a-t-il si deux écritures qui ne diffèrent que par l'ordre des facteurs sont considérées comme identiques ?

## Hints

1. $1\,000\,000 = 2^6 \times 5^6$. Chaque facteur est de la forme $2^a \times 5^b$. Que vaut la somme des exposants de $2$ des trois facteurs ?
2. Compter les triplets $(a_1, a_2, a_3)$ d'entiers positifs ou nuls de somme $6$ : fixe $a_1$ et compte les choix pour $a_2$.
3. Pour la question 2, sépare les écritures selon que les trois facteurs sont égaux, que deux seulement sont égaux, ou qu'ils sont tous différents. Combien de fois chaque cas a-t-il été compté dans la question 1 ?

## Solution

On a $1\,000\,000 = 10^6 = 2^6 \times 5^6$. Les diviseurs de $10^6$ sont donc les nombres
$2^a \times 5^b$ avec $0 \leq a \leq 6$ et $0 \leq b \leq 6$.

**1. Avec l'ordre.** Écrivons les trois facteurs $2^{a_1} 5^{b_1}$, $2^{a_2} 5^{b_2}$,
$2^{a_3} 5^{b_3}$. Leur produit vaut $10^6$ exactement quand

$$a_1 + a_2 + a_3 = 6 \qquad \text{et} \qquad b_1 + b_2 + b_3 = 6 .$$

Comptons les triplets $(a_1, a_2, a_3)$ d'entiers positifs ou nuls de somme $6$ : si $a_1$ est
fixé (de $0$ à $6$), $a_2$ peut prendre $7 - a_1$ valeurs et $a_3$ est imposé. Il y a

$$7 + 6 + 5 + 4 + 3 + 2 + 1 = 28$$

triplets. Il y en a autant pour les $b_i$, et les deux choix sont indépendants :
$28 \times 28 = 784$ écritures ordonnées.

**2. Sans l'ordre.** Classons les $784$ écritures ordonnées.

- *Trois facteurs égaux.* Il faudrait $A^3 = 10^6$, donc $A = 100$. Une seule écriture, $100 \times 100 \times 100$, comptée une fois.
- *Exactement deux facteurs égaux.* Écrivons $A \times A \times C$. Alors $A^2$ divise $10^6$, donc $A = 2^a 5^b$ avec $2a \leq 6$ et $2b \leq 6$, soit $a, b \in \{0, 1, 2, 3\}$ : $16$ choix de $A$, et $C = 10^6 / A^2$ est alors imposé. Il faut retirer le cas $A = 100$, où $C = 100$ aussi. Il reste $15$ écritures sans ordre. Chacune apparaît $3$ fois parmi les écritures ordonnées (le facteur différent est en première, deuxième ou troisième position), soit $45$ écritures ordonnées.
- *Trois facteurs différents.* Il reste $784 - 1 - 45 = 738$ écritures ordonnées. Chaque écriture sans ordre de ce type apparaît dans $3 \times 2 \times 1 = 6$ ordres, ce qui donne $738 : 6 = 123$ écritures sans ordre.

Au total : $1 + 15 + 123 = 139$.

**Réponses : $784$ écritures en tenant compte de l'ordre, $139$ sans en tenir compte.**
