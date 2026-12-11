---
id: "41210"
title: "Six pommes et trois fruits pour trois enfants"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, principe-multiplicatif, partage, somme-des-premiers-entiers]
adapted_from: null
see_also: ["41206", "41247", "41209"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30728 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 42"
  url: "https://problems.ru/view_problem_details_new.php?id=30728"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30728.html"
---

## Statement

Trois enfants se partagent $6$ pommes identiques, une orange, une prune et une mandarine. Tous
les fruits doivent être distribués, mais un enfant peut très bien ne rien recevoir.

De combien de façons peuvent-ils faire ce partage ?

## Hints

1. Sépare le problème : d'abord les pommes, ensuite les trois autres fruits. Les deux choix sont indépendants.
2. Chacun des trois fruits différents peut aller à n'importe lequel des trois enfants.
3. Pour les pommes, fixe le nombre de pommes du premier enfant et compte les possibilités pour le deuxième.

## Solution

Le partage des pommes et celui des trois autres fruits sont indépendants : on les compte
séparément puis on multiplie.

**L'orange, la prune et la mandarine.** Chacun de ces trois fruits, tous différents, peut aller
à l'un des trois enfants : $3 \times 3 \times 3 = 27$ façons.

**Les pommes.** Les pommes sont identiques : un partage est décrit par les nombres $a$, $b$, $c$
de pommes reçues par chaque enfant, avec $a + b + c = 6$ et $a, b, c \geq 0$. Si le premier
enfant reçoit $a$ pommes ($a$ de $0$ à $6$), le deuxième en reçoit de $0$ à $6 - a$, soit
$7 - a$ possibilités, et le troisième reçoit le reste. On trouve

$$7 + 6 + 5 + 4 + 3 + 2 + 1 = 28$$

partages des pommes.

**Total.**

$$28 \times 27 = 756 .$$

**Il y a $756$ façons de partager les fruits.**

## Going further

Pourquoi n'a-t-on pas le droit de compter les pommes comme les autres fruits, avec
$3^6 = 729$ façons ? Que compterait ce nombre ?
