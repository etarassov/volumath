---
id: "41447"
title: "Un coffre que six membres sur neuf peuvent ouvrir"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [denombrement, combinaisons, minimum, construction, reformulation]
adapted_from: null
see_also: ["41448"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60384 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2 «Комбинаторика», § 3, задача 02.050"
  url: "https://problems.ru/view_problem_details_new.php?id=60384"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60384.html"
---

## Statement

Une commission internationale compte neuf membres. Ses documents sont rangés dans un coffre, qui se ferme avec plusieurs cadenas différents. Chaque cadenas a plusieurs clés identiques, distribuées aux membres.

Combien faut-il, au minimum, de cadenas, combien de clés faut-il fabriquer, et comment les répartir entre les membres, pour que le coffre puisse être ouvert **si et seulement si** au moins six membres sont réunis ?

## Hints

1. Pour que cinq membres ne puissent pas ouvrir le coffre, il faut qu'un cadenas au moins leur échappe : aucun d'eux n'en a la clé.
2. Combien de membres au minimum doivent avoir la clé d'un cadenas pour que six membres quelconques puissent toujours l'ouvrir ?
3. Montre qu'un même cadenas ne peut échapper qu'à un seul groupe de cinq membres.

## Solution

**Un cadenas a au moins $4$ clés.** Si un cadenas n'avait que $3$ clés ou moins, il y aurait au moins $9 - 3 = 6$ membres sans clé, et ces six membres ne pourraient pas ouvrir le coffre, contrairement à l'énoncé.

**Un cadenas échappe à au plus un groupe de cinq membres.** Un groupe de cinq membres ne peut pas ouvrir le coffre s'il existe un cadenas dont il n'a aucune clé. Les clés de ce cadenas sont alors détenues par les $9 - 5 = 4$ autres membres. Comme il y a au moins $4$ clés, ce cadenas a exactement $4$ clés, détenues par les quatre autres membres : le groupe de cinq est donc déterminé par le cadenas.

**Nombre de cadenas.** Il y a $\binom{9}{5} = 126$ groupes de cinq membres, et chacun doit échapper à au moins un cadenas, et un même cadenas ne peut servir pour deux groupes différents. Il faut donc au moins $126$ cadenas, et chacun a au moins $4$ clés.

**Construction.** On prend un cadenas pour chaque groupe de cinq membres, et l'on donne ses $4$ clés aux quatre membres qui ne sont pas dans ce groupe. Alors :

- un groupe de cinq membres ne peut pas ouvrir le cadenas qui lui est associé, car il n'en a aucune clé ;
- un groupe de six membres ou plus ouvre tous les cadenas : le cadenas associé à un groupe $G$ de cinq membres a ses clés chez les quatre membres hors de $G$, et six membres ne peuvent pas tous être dans $G$, donc l'un d'eux a une clé.

**Réponse : $126$ cadenas, $4$ clés par cadenas, soit $4 \times 126 = 504$ clés.** Chaque membre en reçoit $\dfrac{504}{9} = 56$ : une clé pour chaque cadenas associé à un groupe de cinq qui ne le contient pas, soit $\binom{8}{5} = 56$ cadenas.
