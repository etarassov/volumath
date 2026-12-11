---
id: "41218"
title: "Des équipes de volley de six joueurs"
grade: 12
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, combinaisons, equipes, factorielle]
adapted_from: null
see_also: ["41201", "41202", "41220"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60398 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 3, задача 2.64"
  url: "https://problems.ru/view_problem_details_new.php?id=60398"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60398.html"
---

## Statement

On veut répartir un groupe de sportifs en équipes de volley de $6$ joueurs. Les équipes ne sont ni
nommées ni numérotées. De combien de façons peut-on le faire si le groupe compte

1. $12$ sportifs ?
2. $24$ sportifs ?

## Hints

1. Range les sportifs en file, puis coupe la file en paquets de $6$ consécutifs. Combien de files donnent la même répartition ?
2. On peut permuter les joueurs à l'intérieur de chaque équipe, et permuter les équipes entre elles.

## Solution

**Méthode générale.** Rangeons les $6k$ sportifs en file ($(6k)!$ façons), puis formons les
équipes avec les $6$ premiers, les $6$ suivants, etc. Toutes les répartitions s'obtiennent ainsi.
Une même répartition provient de plusieurs files : on peut réordonner les $6$ joueurs à
l'intérieur de chaque équipe ($6!$ façons pour chacune des $k$ équipes) et réordonner les $k$
équipes entre elles ($k!$ façons). Le nombre de répartitions est donc

$$\frac{(6k)!}{(6!)^k \times k!} .$$

**1. Douze sportifs** ($k = 2$) :

$$\frac{12!}{(6!)^2 \times 2!} = \frac{1}{2}\binom{12}{6} = \frac{924}{2} = 462 .$$

**2. Vingt-quatre sportifs** ($k = 4$) :

$$\frac{24!}{(6!)^4 \times 4!} = 96\,197\,645\,544 .$$

**Réponses : $462$ répartitions pour $12$ sportifs, $\frac{24!}{4! \times (6!)^4} = 96\,197\,645\,544$ pour $24$ sportifs.**
