---
id: "41904"
title: "Dix-sept élèves au club de maths"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [graphe, degre, lemme-des-poignees-de-main, parite, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["41901", "13604"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 103986 ; кружок МЦНМО, 7 класс, 2005/2006, занятие 3 «Чётность», задача 10"
  url: "https://problems.ru/view_problem_details_new.php?id=103986"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/103986.html"
---

## Statement

Dix-sept élèves sont venus à la troisième séance du club de mathématiques. Peut-il arriver que chaque fille connaisse exactement trois des élèves présents et que chaque garçon en connaisse exactement cinq ?

(Si Léa connaît Hugo, alors Hugo connaît Léa.)

## Hints

1. Note combien d'élèves chaque élève connaît. Que remarques-tu sur ces nombres ?
2. Additionne ces nombres pour les $17$ élèves. Comment une même relation « se connaître » est-elle comptée dans cette somme ?
3. Une somme de $17$ nombres impairs est-elle paire ou impaire ?

## Solution

**Non, c'est impossible.**

Supposons que ce soit possible. Chaque élève connaît alors $3$ ou $5$ élèves : dans les deux cas, un nombre **impair**.

Additionnons, pour les $17$ élèves, le nombre d'élèves qu'ils connaissent. Chaque couple de personnes qui se connaissent est compté **deux fois** : une fois pour chacune des deux personnes. La somme est donc le double du nombre de couples de personnes qui se connaissent, c'est un nombre **pair**.

Mais cette somme est aussi une somme de $17$ nombres impairs. Or une somme d'un nombre impair de nombres impairs est impaire (deux nombres impairs font un pair, et il reste un nombre impair à ajouter). C'est une contradiction.

**Conclusion.** Ce n'est pas possible : avec $17$ élèves, les connaissances ne peuvent pas toutes se répartir ainsi.

## Going further

Le même argument montre que, dans un groupe de personnes où chacune connaît un nombre impair d'autres personnes, le nombre de personnes est pair. Voir « Sept poignées de main chacun ».
