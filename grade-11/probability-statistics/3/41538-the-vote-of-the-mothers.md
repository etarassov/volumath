---
id: "41538"
title: "Le vote des mamans"
grade: 11
theme: probability-statistics
difficulty: 3
duration_min: 20
tags: [probabilite, denombrement, combinaisons, evenement-contraire, equiprobabilite]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65299, question a) seulement ; Заочная олимпиада по теории вероятностей и статистике, 2010, задача 7. La question b) du site (plus de deux spectacles) n'est pas reprise : sa réponse « 1 » suppose tacitement des spectacles de même effectif"
  url: "https://problems.ru/view_problem_details_new.php?id=65299"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65299.html"
---

## Statement

Deux spectacles sont en finale d'un concours scolaire. Dans le premier jouent $n$ élèves de la classe A, dans le second $n$ élèves de la classe B. Les $2n$ mamans de ces $2n$ élèves assistent au concours, et elles votent pour désigner le meilleur spectacle.

On sait que **exactement la moitié** des mamans votent honnêtement pour le meilleur spectacle, et que l'autre moitié vote dans tous les cas pour le spectacle où joue son enfant. On ne sait pas quelles mamans sont honnêtes (tous les choix des $n$ mamans honnêtes parmi les $2n$ sont équiprobables).

Quelle est la probabilité que le meilleur spectacle gagne avec strictement plus de voix que l'autre ?

## Hints

1. Combien de voix le meilleur spectacle reçoit-il au moins ?
2. Dans quel seul cas le meilleur spectacle ne gagne-t-il pas ? Que dire de la répartition des mamans non honnêtes ?
3. Compter les façons de choisir les $n$ mamans non honnêtes parmi $2n$, puis les cas défavorables.

## Solution

**Les voix.** Les $n$ mamans honnêtes votent toutes pour le meilleur spectacle. Il reçoit donc au moins $n$ voix sur $2n$, la moitié des voix. Il ne peut donc pas perdre ; il ne peut qu'être à égalité.

**Le seul cas défavorable.** L'égalité n'arrive que si les $n$ mamans non honnêtes votent toutes pour le moins bon spectacle, c'est-à-dire si leurs enfants jouent tous dans le moins bon spectacle. Cela signifie que les $n$ mamans non honnêtes sont exactement les $n$ mamans des enfants du moins bon spectacle.

**Probabilité de l'égalité.** Il y a $\binom{2n}{n}$ façons de choisir les $n$ mamans non honnêtes parmi les $2n$, toutes équiprobables, et une seule est défavorable. La probabilité d'égalité est $\frac{1}{\binom{2n}{n}}$.

**Conclusion.** La probabilité que le meilleur spectacle gagne avec une majorité stricte est
$$1 - \frac{1}{\binom{2n}{n}}.$$
Par exemple, pour $n = 2$ : $1 - \frac{1}{6} = \frac{5}{6}$.
