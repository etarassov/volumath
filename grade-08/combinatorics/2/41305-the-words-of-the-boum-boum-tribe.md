---
id: "41305"
title: "Les mots de la tribu Boum-Boum"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, complementaire, principe-multiplicatif, mots]
adapted_from: null
see_also: ["41315", "41235", "41237", "41238"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30336 ; Генкин С.А., Итенберг И.В., Фомин Д.В. «Ленинградские математические кружки», Киров, 1994, гл. 3, задача 027"
  url: "https://problems.ru/view_problem_details_new.php?id=30336"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30336.html"
---

## Statement

L'alphabet de la tribu Boum-Boum compte six lettres. Un **mot** de leur langue est n'importe
quelle suite de six lettres dans laquelle **au moins deux lettres sont identiques**.

Combien la langue de la tribu Boum-Boum compte-t-elle de mots ?

## Hints

1. Compter directement les suites qui ont « au moins deux lettres identiques » est pénible : il
   y a beaucoup de cas (deux pareilles, trois pareilles, deux paires…).
2. Compte plutôt toutes les suites de six lettres, puis celles qui **ne sont pas** des mots.
3. Une suite qui n'est pas un mot a ses six lettres toutes différentes.

## Solution

Comptons d'abord **toutes** les suites de six lettres. Chacune des six positions peut recevoir
n'importe laquelle des six lettres, indépendamment des autres, donc il y a

$$6 \times 6 \times 6 \times 6 \times 6 \times 6 = 6^6 = 46\,656$$

suites.

Parmi elles, les suites qui **ne sont pas** des mots sont celles dont les six lettres sont
toutes différentes. Pour la première position on a $6$ choix, pour la deuxième $5$ (il faut
éviter la première lettre), puis $4$, $3$, $2$ et $1$ : il y en a $6! = 720$.

Les mots sont toutes les autres suites :

$$6^6 - 6! = 46\,656 - 720 = 45\,936.$$

**La langue compte $45\,936$ mots.** Presque toutes les suites de six lettres sont des mots :
il est rare que six lettres tirées au hasard soient toutes différentes.
