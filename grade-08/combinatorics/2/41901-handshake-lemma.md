---
id: "41901"
title: "Le nombre de mains serrées"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [graphe, degre, lemme-des-poignees-de-main, parite, double-comptage]
adapted_from: null
see_also: ["41904", "13604", "4214", "41905", "41910", "41911", "41912", "41926", "41927", "41928", "41930", "41932", "41934", "41935", "41839", "41830", "41832", "41837", "41827", "4215", "41808", "41817", "41816", "41812", "41807", "41804", "41801", "41811", "41806"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 87972 ; источник не указан (фольклор, теорема о сумме степеней вершин графа)"
  url: "https://problems.ru/view_problem_details_new.php?id=87972"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/87972.html"
---

## Statement

Pendant une soirée, certains invités se serrent la main. Chaque poignée de main réunit deux invités différents, et deux invités se serrent la main au plus une fois. À la fin, chaque invité annonce le nombre de mains qu'il a serrées.

a) Montrer que la somme de tous les nombres annoncés est égale au **double** du nombre total de poignées de main. En particulier, cette somme est un nombre pair.

b) Montrer que le nombre d'invités qui ont serré un **nombre impair** de mains est pair.

## Hints

1. Fais un petit exemple : trois invités, deux poignées de main. Additionne ce que chacun annonce et compare au nombre de poignées de main.
2. Une poignée de main est annoncée par combien de personnes ?
3. Pour la question b, sépare les invités en deux groupes : ceux qui annoncent un nombre pair, ceux qui annoncent un nombre impair. Que sais-tu de la somme du premier groupe ? Et de la somme totale ?
4. Une somme de nombres impairs est paire exactement quand il y a un nombre pair de termes.

## Solution

**a)** Notons $P$ le nombre total de poignées de main. Quand on additionne les nombres annoncés par tous les invités, chaque poignée de main est comptée **deux fois** : une fois par chacune des deux personnes qui se sont serré la main. La somme vaut donc $2P$, c'est un nombre pair.

**b)** Séparons les invités en deux groupes :

- ceux qui ont serré un nombre pair de mains ;
- ceux qui ont serré un nombre impair de mains.

La somme totale est paire d'après a. La somme des nombres annoncés par le premier groupe est une somme de nombres pairs, donc elle est paire. Il en résulte que la somme des nombres annoncés par le second groupe est elle aussi paire : en effet, un nombre pair moins un nombre pair est pair.

Or le second groupe n'annonce que des nombres impairs. Une somme de nombres impairs n'est paire que s'il y a un nombre **pair** de termes : deux nombres impairs donnent un nombre pair, trois en donnent un impair, quatre un pair, et ainsi de suite. Le second groupe compte donc un nombre pair de personnes.

**Conclusion.** La somme des nombres annoncés vaut $2P$, et le nombre d'invités qui ont serré un nombre impair de mains est toujours pair.

## Going further

Dessine chaque invité comme un point et chaque poignée de main comme un trait entre deux points. On obtient un **graphe** : les points s'appellent les **sommets**, les traits les **arêtes**, et le nombre de traits qui partent d'un sommet est son **degré**. Ce que tu viens de démontrer s'énonce alors ainsi : dans un graphe, la somme des degrés vaut deux fois le nombre d'arêtes, et il y a un nombre pair de sommets de degré impair. C'est le **lemme des poignées de main**, qui sert dans de nombreux problèmes.
