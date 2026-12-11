---
id: "42029"
title: "Les deux marieuses : bruns et blondes en même temps"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, couplage, cycle, disjonction-de-cas, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65392 ; Турнир городов, 25-й (2003/04), осенний тур, основной вариант, 10-11 класс, задача 1, et 8-9 класс, задача 2 (Эвнин А.Ю.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65392"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65392.html"
---

## Statement

Il y a plusieurs jeunes hommes, et chacun connaît certaines jeunes filles. Deux marieuses savent qui connaît qui.

La première marieuse déclare : « Je peux marier **tous les bruns** en même temps, chacun avec une jeune fille qu'il connaît ! » La seconde dit : « Et moi, je peux caser **toutes les blondes** : chacune épousera un jeune homme qu'elle connaît ! »

Un amateur de mathématiques, qui a tout entendu, dit : « Dans ce cas, on peut faire les deux en même temps : marier tous les bruns **et** toutes les blondes, chacun avec une personne qu'il ou elle connaît ! » (Un jeune homme ou une jeune fille n'épouse qu'une personne, et un blond ou un brun n'est pas forcément marié à un autre blond ou brun.) A-t-il raison ?

## Hints

1. Dessinez les jeunes hommes et les jeunes filles comme des points. Tracez en rouge les mariages proposés par la première marieuse, en bleu ceux de la seconde.
2. Dans ce dessin, chaque point touche au plus un trait rouge et au plus un trait bleu. À quoi ressemblent les « morceaux » du dessin ?
3. Traitez séparément les cycles et les chaînes. Dans une chaîne, regardez les deux extrémités.

## Solution

**Réponse : oui, il a raison.**

Dessinons les jeunes gens et les jeunes filles comme des points. Traçons en **rouge** les mariages $R$ proposés par la première marieuse (chaque brun est relié à la jeune fille qu'elle lui destine) et en **bleu** ceux $B$ proposés par la seconde (chaque blonde est reliée au jeune homme qu'on lui destine). Chaque point touche au plus un trait rouge et au plus un trait bleu. Le dessin se décompose donc en deux sortes de morceaux : des **cycles** et des **chaînes**, dont les traits sont alternativement rouges et bleus (sur une chaîne ou un cycle, on suit les traits en alternant, car un point ne peut pas avoir deux traits de la même couleur). Un homme et une fille se trouvent toujours à chaque extrémité d'un trait : les points alternent donc homme, fille, homme, fille, etc. Tout cycle a donc un nombre pair de points.

On veut choisir dans chaque morceau un ensemble de traits **sans point commun** (des mariages) qui touche tous les bruns et toutes les blondes de ce morceau. Tout brun touche un trait rouge, toute blonde un trait bleu.

- **Un cycle** a un nombre pair de points : on prend un trait sur deux (par exemple tous les traits rouges). Tous les points du cycle sont mariés.
- **Une chaîne à nombre pair de points** : on prend un trait sur deux en partant d'une extrémité. Tous les points sont mariés.
- **Une chaîne à nombre impair de points** : elle a un nombre pair de traits, et ses deux extrémités sont de même sorte (deux hommes ou deux filles). Les traits alternent rouge, bleu, ..., donc une extrémité ne touche qu'un trait rouge, l'autre qu'un trait bleu.
  - Si les deux extrémités sont des jeunes hommes : celui qui ne touche qu'un trait **bleu** n'est pas touché par un trait rouge, donc il n'est pas brun. On l'écarte : il reste une chaîne à nombre pair de points, que l'on marie en prenant un trait sur deux.
  - Si les deux extrémités sont des jeunes filles : celle qui ne touche qu'un trait **rouge** n'est pas touchée par un trait bleu, donc elle n'est pas blonde. On l'écarte, et on marie le reste de la chaîne de la même façon.

Dans tous les cas, les personnes écartées ne sont ni brunes ni blondes. Tous les bruns et toutes les blondes sont mariés, chacun à une personne qu'il ou elle connaît (tous les traits du dessin relient des personnes qui se connaissent).

**Conclusion.** L'amateur a raison.
