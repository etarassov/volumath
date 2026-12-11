---
id: "41923"
title: "Quatre cent cinquante députés se giflent, comment former une commission ?"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [graphe, principe-extremal, maximum, demonstration, raisonnement-par-l-absurde]
adapted_from: null
see_also: []
same_as: ["11205"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98211 ; Турнир городов, 15-й (1993/1994), весенний тур, основной вариант, 8-9 класс, задача 3 (автор Вялый М.Н.) ; задача 107762 (1994 députés, commission de 665) est la même avec d'autres nombres"
  url: "https://problems.ru/view_problem_details_new.php?id=98211"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98211.html"
---

## Statement

Dans un parlement de $450$ députés, chaque député a giflé **exactement un** de ses collègues.

Montrer qu'on peut former une commission de $150$ députés dans laquelle personne n'a giflé un autre membre de la commission.

## Hints

1. Dans une commission, aucun membre n'a giflé un autre membre. Cherche la commission **la plus grande possible** de cette sorte. Notons-la $A$.
2. Prends un député $D$ qui n'est pas dans $A$. Pourquoi ne peut-on pas l'ajouter à $A$ ?
3. Il y a donc deux sortes de députés hors de $A$ : ceux qui ont reçu une gifle d'un membre de $A$, et ceux qui ont giflé un membre de $A$. Combien y en a-t-il de chaque sorte, au plus, par rapport à $|A|$ ?
4. Les députés qui ont giflé un membre de $A$ forment, eux aussi, une commission où personne n'a giflé un autre membre.

## Solution

Parmi toutes les commissions où personne n'a giflé un autre membre, choisissons-en une qui a le plus de membres. Notons-la $A$, et soit $a$ son nombre de membres. Il suffit de montrer que $a \geq 150$.

Prenons un député $D$ qui n'est pas dans $A$. On ne peut pas l'ajouter à $A$ (sinon $A$ ne serait pas la plus grande) : c'est donc que $D$ a giflé un membre de $A$, ou qu'un membre de $A$ a giflé $D$. Les députés qui ne sont pas dans $A$ se rangent ainsi en deux groupes (un député peut appartenir aux deux) :

- le groupe $B$ des députés qui ont **reçu** une gifle d'un membre de $A$ ;
- le groupe $C$ des députés qui ont **donné** une gifle à un membre de $A$.

*Le groupe $B$ compte au plus $a$ députés.* Chaque membre de $A$ a donné une seule gifle, donc au plus $a$ députés ont reçu une gifle d'un membre de $A$.

*Le groupe $C$ compte au plus $a$ députés.* Chaque député de $C$ a donné sa seule gifle à un membre de $A$ : aucun député de $C$ n'a donc giflé un autre député de $C$. Le groupe $C$ est une commission où personne n'a giflé un autre membre. Comme $A$ est la plus grande de ces commissions, $C$ compte au plus $a$ députés.

**On additionne.** Les $450$ députés sont soit dans $A$, soit dans $B$, soit dans $C$. Donc
$$450 \leq a + a + a = 3a,$$
c'est-à-dire $a \geq 150$.

**Conclusion.** La commission $A$ compte au moins $150$ députés : on peut en prendre $150$ pour former la commission demandée.

## Going further

Avec $1994$ députés, quelle taille de commission peut-on garantir par la même méthode ? Et avec $n$ députés ?
