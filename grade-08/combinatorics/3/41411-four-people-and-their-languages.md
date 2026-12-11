---
id: "41411"
title: "Quatre personnes et leurs langues"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, paires, double-comptage, raisonnement-par-l-absurde]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31363 ; Иванов С.В., «Математический кружок», гл. 14 «Разные задачи», задача 19"
  url: "https://problems.ru/view_problem_details_new.php?id=31363"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/31363.html"
---

## Statement

Dans un groupe, chacun parle une ou plusieurs langues. On sait que **trois personnes quelconques** du groupe peuvent toujours discuter ensemble, éventuellement grâce à l'une d'elles qui sert d'interprète aux deux autres.

a) Le groupe compte $4$ personnes. Montrer qu'on peut les répartir en deux paires, de sorte que les deux personnes de chaque paire aient une langue commune.

b) Même question pour un groupe de $100$ personnes, à répartir en $50$ paires.

c) Même question pour un groupe de $102$ personnes.

## Hints

1. Dessine un point par personne et relie deux points quand les personnes ont une langue commune. Que signifie « trois personnes peuvent discuter » en termes de traits ?
2. En a), il y a $4$ trios possibles. Compte les traits : chaque trio en contient au moins deux, et chaque trait appartient à deux trios.
3. Les $6$ traits possibles se groupent en $3$ répartitions en paires. Si aucune ne marche, combien de traits au plus ?
4. Pour b) et c), découpe le grand groupe en groupes de $4$.

## Solution

Dessinons un point par personne et relions deux points par un trait quand les deux personnes ont une langue commune. Trois personnes peuvent discuter, éventuellement avec un interprète, exactement quand au moins **deux** des trois traits possibles entre elles sont tracés : l'interprète est relié aux deux autres, ou bien tout le monde est relié.

**a)** Appelons les personnes $A$, $B$, $C$, $D$. Il y a trois façons de les répartir en deux paires :
$$\{AB, CD\}, \qquad \{AC, BD\}, \qquad \{AD, BC\}.$$
Ces trois répartitions utilisent chacune deux des $6$ traits possibles, et chaque trait possible apparaît dans exactement une répartition.

Supposons qu'aucune répartition ne convienne. Alors, dans chacune, au moins un des deux traits manque, et il y a **au plus $3$ traits** tracés.

Comptons maintenant les traits autrement. Il y a $4$ trios : $ABC$, $ABD$, $ACD$, $BCD$. Chacun contient au moins $2$ traits, ce qui fait au moins $8$ en additionnant. Mais un trait, par exemple $AB$, appartient à exactement $2$ trios ($ABC$ et $ABD$) : dans cette addition, chaque trait est compté deux fois. Il y a donc **au moins $8 : 2 = 4$ traits**.

Au plus $3$ et au moins $4$ : c'est impossible. Une des trois répartitions convient donc.

**b)** Découpons les $100$ personnes en $25$ groupes de $4$, n'importe comment. Dans chaque groupe, trois personnes quelconques peuvent toujours discuter, donc, d'après a), on peut former deux paires qui ont chacune une langue commune. On obtient ainsi $50$ paires.

**c)** Prenons trois personnes quelconques. Elles peuvent discuter, donc au moins deux d'entre elles ont une langue commune : formons cette première paire. Il reste $100$ personnes, qui vérifient toujours l'hypothèse, et on conclut avec b).

**Dans les trois cas, la répartition en paires est possible.**

## Going further

Le même découpage montre que le résultat vaut pour **tout** groupe d'un nombre pair de personnes : on forme des groupes de $4$, et s'il reste deux personnes de trop, on commence par une paire tirée d'un trio, comme en c).
