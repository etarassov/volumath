---
id: "41415"
title: "Quatre coureurs, ou une équipe de relais"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, combinaisons, arrangements, principe-multiplicatif]
adapted_from: null
see_also: ["13808", "41416"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30735 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 49"
  url: "https://problems.ru/view_problem_details_new.php?id=30735"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30735.html"
---

## Statement

Un club d'athlétisme compte $30$ membres.

a) Il faut choisir $4$ membres pour courir ensemble un $1000$ mètres. De combien de façons peut-on le faire ?

b) Il faut maintenant former une équipe de relais $100\text{ m} + 200\text{ m} + 300\text{ m} + 400\text{ m}$ : chacun des quatre coureurs choisis fait une seule des quatre distances. De combien de façons peut-on former cette équipe ?

## Hints

1. Commence par b) : on choisit le coureur du $100$ m, puis celui du $200$ m…
2. En a), les quatre coureurs ne sont pas distingués. Combien de façons différentes de distribuer les quatre distances à un même groupe de quatre ?

## Solution

**b)** Dans le relais, chaque coureur a un rôle précis. On choisit le coureur du $100$ m parmi $30$, celui du $200$ m parmi les $29$ autres, puis $28$ et $27$ choix. Cela fait
$$30 \times 29 \times 28 \times 27 = 657\,720$$
équipes de relais.

**a)** Pour le $1000$ m, seul compte le groupe des quatre coureurs. Chaque groupe de quatre donne des équipes de relais différentes selon la façon de distribuer les quatre distances : $4 \times 3 \times 2 \times 1 = 24$ façons. Le comptage de b) a donc compté chaque groupe $24$ fois, et le nombre de groupes est
$$\frac{657\,720}{24} = 27\,405.$$

**Réponses : a) $27\,405$ façons ; b) $657\,720$ façons.**

## Going further

Retenir la démarche : compter **avec** l'ordre, puis diviser par le nombre d'ordres possibles d'un même groupe. Le nombre de groupes de $k$ personnes parmi $n$ se note $\binom{n}{k}$ ; ici $\binom{30}{4} = 27\,405$.
