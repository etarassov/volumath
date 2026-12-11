---
id: "41203"
title: "Des nombres à dix chiffres de petite somme"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, chiffres, disjonction-de-cas, somme-des-chiffres]
adapted_from: null
see_also: ["5208", "41204"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30705 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 19"
  url: "https://problems.ru/view_problem_details_new.php?id=30705"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30705.html"
---

## Statement

Combien existe-t-il de nombres de dix chiffres dont la somme des chiffres vaut

1. $2$ ?
2. $3$ ?
3. $4$ ?

On rappelle qu'un nombre de dix chiffres ne commence pas par $0$.

## Hints

1. Presque tous les chiffres sont des zéros. Commence par chercher quels chiffres non nuls peuvent apparaître : de combien de façons $3$ s'écrit-il comme une somme d'entiers strictement positifs, sans tenir compte de l'ordre ?
2. Le premier chiffre n'est pas $0$ : c'est donc l'un des chiffres non nuls. Il reste à placer les autres chiffres non nuls parmi les $9$ positions suivantes.
3. Pour placer deux chiffres $1$ parmi $9$ positions, compte les paires de positions : $9 \times 8$ listes ordonnées, chaque paire comptée deux fois.

## Solution

Dans tous les cas, le premier chiffre est non nul. Il faut compter les façons de placer les
chiffres non nuls ; tous les autres chiffres sont des $0$.

Rappelons deux résultats utiles. Choisir $2$ positions parmi $9$ (sans ordre) se fait de
$\frac{9 \times 8}{2} = 36$ façons. Choisir $3$ positions parmi $9$ se fait de
$\frac{9 \times 8 \times 7}{6} = 84$ façons, car chaque groupe de trois positions apparaît dans
$6$ ordres.

**1. Somme $2$.** Les chiffres non nuls forment $2$ ou $1 + 1$.

- Un seul chiffre $2$ : il est forcément en tête, $2\,000\,000\,000$. **1** nombre.
- Deux chiffres $1$ : l'un est en tête, l'autre à l'une des $9$ autres positions. **9** nombres.

Total : $1 + 9 = 10$.

**2. Somme $3$.** Les chiffres non nuls forment $3$, ou $2 + 1$, ou $1 + 1 + 1$.

- $3$ seul, en tête : **1** nombre.
- $2$ et $1$ : soit le $2$ est en tête et le $1$ à l'une des $9$ autres places, soit l'inverse : $9 + 9 = $ **18** nombres.
- Trois $1$ : l'un en tête, les deux autres sur $2$ positions parmi $9$ : **36** nombres.

Total : $1 + 18 + 36 = 55$.

**3. Somme $4$.** Les écritures de $4$ sont $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$ et $1 + 1 + 1 + 1$.

- $4$ seul : **1** nombre.
- $3$ et $1$ : comme pour $2$ et $1$, **18** nombres.
- Deux $2$ : l'un en tête, l'autre à l'une des $9$ places : **9** nombres.
- $2$, $1$, $1$ : si le $2$ est en tête, les deux $1$ occupent $2$ positions parmi $9$, soit $36$ nombres. Si un $1$ est en tête, il faut placer le $2$ ($9$ choix) puis l'autre $1$ ($8$ choix), soit $72$ nombres. En tout **108** nombres.
- Quatre $1$ : l'un en tête, les trois autres sur $3$ positions parmi $9$ : **84** nombres.

Total : $1 + 18 + 9 + 108 + 84 = 220$.

**Réponses : $10$, $55$ et $220$ nombres.**

## Going further

Ces trois nombres se calculent aussi d'un seul coup. Retirons $1$ au premier chiffre : on cherche
alors dix chiffres, tous positifs ou nuls, de somme $1$, $2$ ou $3$. C'est le problème de la
répartition d'objets identiques dans des boîtes (voir l'exercice 41204), et l'on trouve
$\binom{10}{1} = 10$, $\binom{11}{2} = 55$ et $\binom{12}{3} = 220$. Jusqu'à quelle somme cette
méthode reste-t-elle valable sans précaution ?
