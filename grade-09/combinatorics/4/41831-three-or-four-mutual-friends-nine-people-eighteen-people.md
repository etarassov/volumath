---
id: "41831"
title: "Trois amis ou quatre amis : neuf personnes, dix-huit personnes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, principe-des-tiroirs, raisonnement-par-l-absurde, degre, parite, ramsey, coloriage]
adapted_from: null
see_also: ["0235"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30817 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 13, «Графы-2», задача 39 (suite : 30818, Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 13, «Графы-2», задача 40 ; Иванов С.В., Математический кружок, гл. 5)"
  url: "https://problems.ru/view_problem_details_new.php?id=30817"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30817.html"
---

## Statement

Dans un groupe, deux personnes quelconques sont soit **amies**, soit **ennemies** (une seule des deux).

a) Dans un groupe de $9$ personnes, montrer qu'il y a toujours quatre personnes amies deux à deux, ou bien trois personnes ennemies deux à deux.

b) Dans un groupe de $18$ personnes, montrer qu'il y a toujours quatre personnes amies deux à deux, ou bien quatre personnes ennemies deux à deux.

## Hints

1. Commence par le cas de $6$ personnes : montre qu'il y a toujours trois amis deux à deux, ou trois ennemis deux à deux (c'est l'exercice « Trois amis ou trois inconnus »).
2. a) Regarde les amis d'une personne. S'il y en a au moins $6$, utilise le cas de $6$ personnes. Sinon, regarde ses ennemis.
3. a) Peut-il arriver que chacune des $9$ personnes ait exactement $5$ amis ?
4. b) Prends une personne : elle a au moins $9$ amis ou au moins $9$ ennemis. Applique a) en échangeant éventuellement le rôle des amis et des ennemis.

## Solution

**Cas de $6$ personnes.** Prenons une personne $P$. Parmi les $5$ autres, au moins $3$ sont soit toutes ses amies, soit toutes ses ennemies (principe des tiroirs). Disons que $P$ a trois amis $X, Y, Z$ (l'autre cas est identique en échangeant « amis » et « ennemis »). Si deux d'entre eux, par exemple $X$ et $Y$, sont amis, alors $P, X, Y$ sont trois amis deux à deux. Sinon, $X, Y, Z$ sont ennemis deux à deux. Dans tous les cas, on a trois amis deux à deux ou trois ennemis deux à deux.

**a)** Soit $P$ une personne parmi les $9$.

*Premier cas : $P$ a au moins $6$ amis.* Prenons-en $6$. D'après le cas de $6$ personnes, parmi eux il y a trois ennemis deux à deux (c'est gagné), ou trois amis deux à deux, qui avec $P$ font **quatre** amis deux à deux (c'est gagné).

*Deuxième cas : personne n'a plus de $5$ amis.* Il est impossible que chacune des $9$ personnes ait exactement $5$ amis : la somme des nombres d'amis serait $45$, un nombre impair, alors qu'elle doit être paire. Donc quelqu'un, appelons-le $P$, a au plus $4$ amis, donc au moins $8 - 4 = 4$ ennemis. Prenons-en $4$. Si deux d'entre eux sont ennemis, ils forment avec $P$ trois ennemis deux à deux. Sinon, ces $4$ personnes sont amies deux à deux. Dans les deux cas, c'est gagné.

**b)** Soit $P$ une personne parmi les $18$ : parmi les $17$ autres, au moins $9$ sont ses amies ou au moins $9$ sont ses ennemies. Supposons que ce soit $9$ amies (l'autre cas est le même en échangeant les rôles). D'après a) appliqué à ces $9$ personnes en échangeant les rôles « amis » et « ennemis », il y a parmi elles **trois amis** deux à deux ou **quatre ennemis** deux à deux. Dans le premier cas, avec $P$ (ami de tous les neuf) cela fait quatre amis deux à deux ; dans le second cas, on a quatre ennemis deux à deux. 

**Conclusion :** dans un groupe de $9$ personnes il y a quatre amis deux à deux ou trois ennemis deux à deux, et dans un groupe de $18$ personnes il y a quatre personnes amies deux à deux ou quatre ennemies deux à deux.
