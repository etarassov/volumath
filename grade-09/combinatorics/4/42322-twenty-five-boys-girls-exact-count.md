---
id: "42322"
title: "Vingt-cinq garçons, des filles et un compte exact"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, ensembles, double-comptage, raisonnement-par-l-absurde, extremal]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 111780 ; Всероссийская олимпиада по математике, 2007, 9 класс, задача 07.4.9.3 (Автор: Волченков С.Г.)"
  url: "https://problems.ru/view_problem_details_new.php?id=111780"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/111780.html"
---

## Statement

$25$ garçons et quelques filles se retrouvent à une fête et font une remarque curieuse : si l'on choisit un groupe d'**au moins $10$ garçons**, puis qu'on ajoute à ce groupe toutes les filles qui connaissent au moins un garçon du groupe, alors le groupe obtenu contient **exactement une fille de plus que de garçons**.

Montrer qu'une fille connaît au moins $16$ garçons.

## Hints

1. Appliquez la remarque à l'ensemble des $25$ garçons : combien de filles connaissent au moins un garçon ?
2. Appliquez-la ensuite à $24$ garçons, tous sauf un. Que dit cela d'une fille précise ?
3. Vous obtenez ainsi $25$ filles « spéciales », une par garçon, plus une fille restante. Montrez que la fille restante connaît beaucoup de garçons.

## Solution

Dans la suite, « connaître » désigne la relation entre un garçon et une fille.

**Les $25$ garçons.** En appliquant la remarque à tous les garçons : exactement $26$ filles en connaissent au moins un.

**Les groupes de $24$ garçons.** Numérotons les garçons $M_1, \ldots, M_{25}$ et appliquons la remarque au groupe de tous sauf $M_i$ (il y a $24 \geq 10$ garçons) : exactement $25$ filles connaissent au moins l'un de ces $24$ garçons. Parmi les $26$ filles qui connaissent au moins un garçon, il y en a donc exactement une, $D_i$, qui ne connaît aucun des $24$ garçons autres que $M_i$. Comme elle connaît au moins un garçon, **$D_i$ ne connaît que $M_i$**. Les filles $D_1, \ldots, D_{25}$ sont toutes différentes (chacune connaît un garçon différent), et il reste une seule fille $Z$ parmi les $26$.

**La fille $Z$ connaît au moins $16$ garçons.** Supposons qu'elle en connaisse au plus $15$. Soit $G$ l'ensemble des garçons qu'elle ne connaît pas : $G$ compte $k \geq 25 - 15 = 10$ garçons. Appliquons la remarque à $G$. Les filles qui connaissent au moins un garçon de $G$ sont :

- les $k$ filles $D_i$ avec $M_i \in G$ ;
- aucune autre : les filles $D_j$ avec $M_j \notin G$ ne connaissent que $M_j$, la fille $Z$ ne connaît personne de $G$, et les filles qui ne sont pas parmi les $26$ ne connaissent aucun garçon.

On trouve donc exactement $k$ filles, alors que la remarque en annonce $k + 1$. Contradiction. Donc $Z$ connaît au moins $16$ garçons. $\blacksquare$
