---
id: "41609"
title: "Combien de plaques d'immatriculation ?"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, principe-multiplicatif]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60337 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 1, задача 02.003. Le format russe (une lettre, trois chiffres, deux lettres, 30 lettres) est remplacé par le format français"
  url: "https://problems.ru/view_problem_details_new.php?id=60337"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60337.html"
---

## Statement

En France, une plaque d'immatriculation s'écrit avec deux lettres, trois chiffres, puis deux
lettres, comme AB-123-CD.

On suppose qu'on utilise $23$ lettres (on évite I, O et U, trop faciles à confondre avec 1, 0
et V) et que les trois chiffres vont de $000$ à $999$.

Combien de plaques différentes peut-on fabriquer ?

## Hints

1. Combien de choix pour la première lettre ? Pour la deuxième ?
2. Combien de choix pour le bloc de trois chiffres ?
3. Les choix des sept caractères sont indépendants.

## Solution

Chacune des quatre lettres peut être choisie de $23$ façons, indépendamment des autres. Le
bloc de trois chiffres est un nombre de $000$ à $999$ : $1\,000$ possibilités. Par le
principe multiplicatif, le nombre de plaques est

$$23 \times 23 \times 1\,000 \times 23 \times 23 = 23^4 \times 1\,000 = 279\,841 \times 1\,000 .$$

**On peut fabriquer $279\,841\,000$ plaques**, près de $280$ millions.

## Going further

Dans le système précédent, une plaque comme 1234 AB 75 portait le numéro du département à la
fin. Pourquoi a-t-on changé de système, alors que le nombre de voitures en circulation en
France est d'environ $40$ millions ?
