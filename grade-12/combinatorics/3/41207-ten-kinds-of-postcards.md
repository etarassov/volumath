---
id: "41207"
title: "Dix sortes de cartes postales"
grade: 12
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, combinaisons-avec-repetition, combinaisons, reformulation]
adapted_from: null
see_also: ["41204", "41222", "7133"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30724 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 38"
  url: "https://problems.ru/view_problem_details_new.php?id=30724"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30724.html"
---

## Statement

Un bureau de poste vend des cartes postales de $10$ modèles différents, en quantité illimitée.
Deux cartes du même modèle sont identiques. De combien de façons peut-on acheter

1. $12$ cartes postales ?
2. $8$ cartes postales ?
3. $8$ cartes postales toutes différentes ?

## Hints

1. Un achat est décrit par le nombre de cartes de chacun des $10$ modèles. Ces dix nombres ont une somme imposée.
2. C'est le rangement de boules identiques (les cartes) dans $10$ boîtes (les modèles), certaines boîtes pouvant rester vides.
3. Pour la dernière question, il suffit de choisir les $2$ modèles que l'on n'achète pas.

## Solution

**Questions 1 et 2.** Un achat est décrit par les nombres $x_1, x_2, \ldots, x_{10}$ de cartes de
chaque modèle. Ce sont des entiers positifs ou nuls de somme $12$ (ou $8$). Cela revient à
ranger $12$ (ou $8$) boules identiques dans $10$ boîtes numérotées, les boîtes pouvant rester
vides.

Alignons les cartes achetées, rangées par modèle, et séparons les modèles par $9$ barres : un
achat de $12$ cartes correspond à une rangée de $12 + 9 = 21$ objets, dont $9$ barres. Il y a
donc

$$\binom{21}{9} = 293\,930$$

achats de $12$ cartes, et de même

$$\binom{17}{9} = 24\,310$$

achats de $8$ cartes.

**Question 3.** Huit cartes toutes différentes, c'est huit modèles distincts, autrement dit le
choix des $2$ modèles non achetés parmi $10$ :

$$\binom{10}{8} = \binom{10}{2} = 45 .$$

**Réponses : $293\,930$ ; $24\,310$ ; $45$.**
