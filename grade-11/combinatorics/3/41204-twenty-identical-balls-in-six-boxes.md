---
id: "41204"
title: "Vingt boules identiques dans six boîtes"
grade: 11
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, combinaisons-avec-repetition, bijection, coefficients-binomiaux, cloisons]
adapted_from: null
see_also: ["1001", "7133", "41205", "41206", "41221", "41247", "41442", "41203", "41207", "41209", "41216", "41781"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30717 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 31, 32 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 3, задачи 2.70, 2.71"
  url: "https://problems.ru/view_problem_details_new.php?id=30717"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30717.html"
---

## Statement

Six boîtes sont numérotées de $1$ à $6$. On veut y ranger $20$ boules identiques. Seul compte le
nombre de boules dans chaque boîte.

1. De combien de façons peut-on le faire si **aucune boîte ne doit rester vide** ?
2. De combien de façons peut-on le faire si certaines boîtes peuvent rester vides ?

## Hints

1. Aligne les $20$ boules. Une répartition dans les six boîtes revient à couper la rangée en six morceaux : les boules du premier morceau vont dans la boîte $1$, etc.
2. Pour la question 1, où peut-on placer les $5$ séparations ? Il y a $19$ espaces entre deux boules voisines.
3. Pour la question 2, deux séparations peuvent être côte à côte. Pense à une rangée de $25$ objets : $20$ boules et $5$ barres.

## Solution

**1. Aucune boîte vide.** Alignons les $20$ boules. Entre deux boules voisines il y a un espace,
soit $19$ espaces en tout. Choisissons $5$ de ces espaces et plaçons-y une barre : la rangée est
coupée en $6$ morceaux non vides, qui donnent dans l'ordre le contenu des boîtes $1$ à $6$.

Inversement, toute répartition sans boîte vide s'obtient ainsi d'une seule façon : on aligne le
contenu de la boîte $1$, puis celui de la boîte $2$, etc., et l'on met une barre à chaque
changement de boîte. Le nombre de répartitions est donc le nombre de façons de choisir $5$
espaces parmi $19$ :

$$\binom{19}{5} = \frac{19 \times 18 \times 17 \times 16 \times 15}{5 \times 4 \times 3 \times 2 \times 1} = 11\,628 .$$

**2. Boîtes vides autorisées.** Cette fois deux barres peuvent se suivre (la boîte entre elles est
vide), et une barre peut être au début ou à la fin. Considérons une rangée de $25$ cases, dans
lesquelles on place $20$ boules et $5$ barres. Les boules situées avant la première barre vont
dans la boîte $1$, celles entre la première et la deuxième barre dans la boîte $2$, …, celles
après la cinquième barre dans la boîte $6$.

Chaque rangée donne une répartition, et chaque répartition provient d'une seule rangée. Une
rangée est déterminée par les positions des $5$ barres parmi les $25$ cases :

$$\binom{25}{5} = \frac{25 \times 24 \times 23 \times 22 \times 21}{120} = 53\,130 .$$

**Réponses : $11\,628$ façons sans boîte vide, $53\,130$ façons si les boîtes peuvent être vides.**

*Remarque.* On peut aussi déduire la question 2 de la question 1 : on ajoute d'abord une boule
dans chaque boîte, puis l'on répartit $26$ boules sans boîte vide, ce qui donne
$\binom{25}{5}$.
