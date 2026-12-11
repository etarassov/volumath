---
id: "41925"
title: "Une boule de neige chacun, trois équipes"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, degre, recurrence, coloriage, demonstration]
adapted_from: null
see_also: []
same_as: ["12605"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 108403 ; Кружок ВМШ 57 школы, 7 класс, 2005/06, занятие 19 «Странные игры», задача 2 (la preuve proposée ici est une récurrence, différente de celle du corrigé)"
  url: "https://problems.ru/view_problem_details_new.php?id=108403"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/108403.html"
---

## Statement

À la récréation, chaque élève d'une école lance une boule de neige sur **exactement un** autre élève.

Montrer qu'on peut répartir tous les élèves en au plus trois équipes, de façon que dans une même équipe personne n'ait lancé de boule de neige sur un coéquipier.

## Hints

1. Essaie avec trois élèves qui se lancent des boules en rond : $A$ sur $B$, $B$ sur $C$, $C$ sur $A$. Combien d'équipes faut-il ?
2. Pour démontrer le cas général, raisonne de proche en proche : retire un élève, répartis les autres, puis replace-le.
3. Lequel retirer ? Compte les boules lancées en tout et celles reçues.
4. Si un élève a reçu au plus une boule, avec combien d'autres élèves est-il « en conflit » ?

## Solution

Démontrons un résultat un peu plus général : si chaque élève lance **au plus une** boule de neige (donc zéro ou une), on peut répartir les élèves en au plus trois équipes comme demandé. On le démontre par récurrence sur le nombre $n$ d'élèves.

**Pour $n = 1$** (ou $n = 2$), c'est évident : une équipe par élève.

**Passage de $n - 1$ à $n$.** On a $n$ élèves, qui lancent au plus $n$ boules en tout. Si chaque élève avait reçu au moins deux boules, il y aurait au moins $2n$ boules lancées : c'est faux. Il existe donc un élève $X$ qui a reçu **au plus une** boule.

Cet élève $X$ est « en conflit » avec au plus **deux** autres élèves : celui qu'il a visé (s'il a lancé une boule) et celui qui l'a visé (au plus un).

Retirons $X$. Chacun des $n - 1$ élèves restants lance encore au plus une boule vers un élève restant. Par hypothèse de récurrence, on peut répartir ces $n - 1$ élèves en au plus trois équipes, sans conflit dans une même équipe.

Remettons $X$. Ses au plus deux élèves en conflit sont dans au plus deux équipes. Il reste donc au moins une des trois équipes sans conflit avec $X$ : on y place $X$.

**Conclusion.** La répartition est possible pour $n$ élèves. Par récurrence, elle est possible pour tout nombre d'élèves.

## Going further

Deux équipes ne suffisent pas toujours : trois élèves qui se lancent des boules en rond le montrent. Donne un exemple de $4$ élèves pour lesquels deux équipes suffisent, et un exemple de $4$ élèves pour lesquels trois équipes sont nécessaires.
