---
id: "41202"
title: "Quinze personnes et des équipes de cinq"
grade: 11
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, combinaisons, equipes, double-comptage]
adapted_from: null
see_also: ["41201", "41218", "41220", "0527"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30702 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 16"
  url: "https://problems.ru/view_problem_details_new.php?id=30702"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30702.html"
---

## Statement

Quinze personnes participent à un tournoi. Les équipes n'ont ni nom ni numéro : seule compte la
composition de chaque équipe.

1. De combien de façons peut-on répartir les $15$ personnes en trois équipes de $5$ ?
2. De combien de façons peut-on choisir parmi ces $15$ personnes **deux** équipes de $5$ (les
   $5$ personnes restantes ne jouent pas) ?

## Hints

1. Pour la question 1, regarde une personne précise, Alice. Combien de choix pour ses coéquipiers ? Puis recommence avec une personne qui n'est pas dans l'équipe d'Alice.
2. Une autre façon de faire : compter les répartitions en équipes **numérotées** $1$, $2$, $3$, puis se demander combien de fois chaque répartition sans numéros a été comptée.
3. Pour la question 2, commence par choisir les $5$ personnes qui ne jouent pas.

## Solution

On utilise le nombre de façons de choisir $k$ personnes parmi $n$, noté $\binom{n}{k}$. Par
exemple

$$\binom{14}{4} = \frac{14 \times 13 \times 12 \times 11}{4 \times 3 \times 2 \times 1} = 1001, \qquad \binom{9}{4} = 126, \qquad \binom{15}{5} = 3003 .$$

**1. Trois équipes.** Prenons une personne précise, Alice. Son équipe est déterminée par ses
$4$ coéquipiers, choisis parmi les $14$ autres : $\binom{14}{4} = 1001$ choix.

Il reste $10$ personnes. Prenons l'une d'elles, Bruno. Son équipe est déterminée par ses $4$
coéquipiers, choisis parmi les $9$ autres personnes restantes : $\binom{9}{4} = 126$ choix. Les
$5$ dernières personnes forment la troisième équipe.

Rien n'est compté deux fois : l'équipe d'Alice et celle de Bruno sont repérées par leur membre
« ancre ». Le nombre de répartitions vaut

$$1001 \times 126 = 126\,126 .$$

*Vérification par une autre méthode.* Avec des équipes numérotées $1$, $2$, $3$, il y aurait
$\binom{15}{5} \times \binom{10}{5} \times 1 = 3003 \times 252 = 756\,756$ répartitions. Chaque
répartition sans numéros correspond à $3 \times 2 \times 1 = 6$ numérotations, et
$756\,756 : 6 = 126\,126$.

**2. Deux équipes seulement.** Choisissons d'abord les $5$ personnes qui ne jouent pas :
$\binom{15}{5} = 3003$ choix. Il reste alors à partager les $10$ autres en deux équipes de $5$
sans nom, ce qui se fait de $\binom{9}{4} = 126$ façons (les coéquipiers de l'une d'elles).

$$3003 \times 126 = 378\,378 .$$

**Réponses : $126\,126$ répartitions en trois équipes, $378\,378$ choix de deux équipes.**
Le second nombre est exactement le triple du premier : choisir deux équipes, c'est choisir une
répartition en trois équipes, puis celle des trois qui ne joue pas.
