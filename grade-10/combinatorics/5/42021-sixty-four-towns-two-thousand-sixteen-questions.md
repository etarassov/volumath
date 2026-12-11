---
id: "42021"
title: "Soixante-quatre villes : il faut 2016 questions"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 40
tags: [graphe, connexite, strategie, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65735 ; Турнир городов, 37-й (2015/16), весенний тур, сложный вариант, 10-11 класс, задача 4 (Кноп К.А.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65735"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65735.html"
---

## Statement

Dans un pays, il y a $64$ villes ; certaines paires de villes sont reliées par une route, mais on ne sait pas lesquelles. On peut choisir n'importe quelle paire de villes et poser la question : « y a-t-il une route entre elles ? », puis on reçoit la réponse. On veut savoir si, dans ce pays, on peut aller de n'importe quelle ville à n'importe quelle autre en suivant des routes.

Montrer qu'aucune stratégie ne permet de le savoir à coup sûr en moins de $2016$ questions.

## Hints

1. Remarquez que $2016 = \dfrac{64 \times 63}{2}$ : c'est le nombre de **toutes** les paires de villes. Il faut donc montrer qu'on peut être obligé de poser toutes les questions.
2. Imaginez un adversaire qui répond aux questions en fonction de celles déjà posées. Il veut qu'à la fin, il reste toujours deux possibilités, « connexe » et « non connexe ».
3. Soit $H$ le graphe formé des routes déjà confirmées et de celles qu'on n'a pas encore demandées. Quand on demande une paire, répondez « non » si cette paire est sur une boucle de $H$ (cela ne casse pas la connexité de $H$), et « oui » sinon.

## Solution

Deux villes sont les sommets, une route une arête. Il y a $\binom{64}{2} = 2016$ paires de villes.

Un adversaire répond aux questions comme suit. À tout moment, il y a trois sortes de paires : celles à qui il a répondu « oui » (**routes confirmées**), celles à qui il a répondu « non » (**sans route**), et celles qu'on n'a pas encore demandées (**inconnues**). Notons $H$ le graphe formé des routes confirmées et des paires inconnues : c'est le graphe de toutes les routes qui **pourraient** exister. Au départ, $H$ contient toutes les paires.

**Règle de l'adversaire.** Quand on demande une paire inconnue $e$ :

- si $e$ fait partie d'une boucle (un cycle) de $H$, il répond « non » : la paire sort de $H$, et $H$ reste connexe (on peut contourner $e$ par le reste de la boucle) ;
- sinon, il répond « oui ».

**Deux propriétés qui restent vraies tout au long du jeu.**

1. $H$ est connexe. Au départ, c'est vrai (toutes les paires) ; un « non » ne l'abîme pas, un « oui » ne change pas $H$.
2. Toute route confirmée est un **pont** de $H$ : en la supprimant, $H$ cesserait d'être connexe, c'est-à-dire qu'elle n'est sur aucune boucle de $H$. En effet, quand elle est confirmée elle n'est sur aucune boucle de $H$, et supprimer une paire de $H$ ne peut pas créer de nouvelle boucle.

**Conclusion.** Supposons qu'une stratégie s'arrête avant d'avoir posé les $2016$ questions : il reste au moins une paire inconnue. Montrons que les routes confirmées ne relient pas toutes les villes. Si elles les reliaient toutes, elles formeraient une structure connexe sur $64$ sommets, sans boucle d'après la propriété 2 : un arbre, avec $63$ arêtes. Toute autre arête de $H$ formerait avec cet arbre une boucle, ce qui est contraire à la propriété 2 : donc $H$ n'aurait pas d'autre arête que ces $63$, et il n'y aurait plus de paire inconnue. C'est absurde.

Ainsi, tant qu'il reste une paire inconnue, deux situations sont compatibles avec toutes les réponses données :

- **toutes les paires inconnues sont des routes** : le graphe est $H$, qui est connexe ;
- **aucune paire inconnue n'est une route** : le graphe est formé des routes confirmées seulement, qui n'est pas connexe d'après ce qui précède.

La stratégie ne peut donc pas conclure : elle ne sait pas dans laquelle des deux situations on se trouve. Pour conclure à coup sûr, elle doit poser les $2016$ questions.
