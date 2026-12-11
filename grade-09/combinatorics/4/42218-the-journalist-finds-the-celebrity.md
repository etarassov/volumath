---
id: "42218"
title: "Le journaliste cherche la personne que tout le monde connaît"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, graphe-oriente, strategie, minimum, algorithme]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98278 ; олимпиада Название Турнир городов Турнир Номер 17 Дата 1995/1996 вариант Вариант осенний тур, основной вариант, 8-9 класс Задача Номер 4 ; журнал Название «Квант« год Год 1996 выпуск Номер 2 Задача Номер М1540"
  url: "https://problems.ru/view_problem_details_new.php?id=98278"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98278.html"
---
## Statement

Un journaliste arrive dans un groupe de $n$ personnes. Il sait que le groupe compte une personne $Z$ qui connaît tous les autres membres du groupe, mais que personne ne connaît. Il peut adresser à n'importe quel membre la question : « Connaissez-vous telle personne ? ». Tout le monde répond la vérité, et on peut poser plusieurs questions à la même personne.

a) Le journaliste peut-il découvrir qui est $Z$ en posant **moins de $n$ questions** ?

b) Quel est le plus petit nombre de questions qui permet de trouver $Z$ à coup sûr ? Démontrer qu'on ne peut pas faire avec moins.

## Hints

1. Pose à $A$ la question : « Connaissez-vous $B$ ? ». Si la réponse est « oui », que sais-tu de $B$ ? Si elle est « non », que sais-tu de $A$ ?
2. Chaque question permet d'éliminer une personne qui ne peut pas être $Z$. Combien de personnes faut-il éliminer ?
3. Pour b) : suppose qu'il ait posé moins de $n-1$ questions et marque, à chaque question, la personne que tu élimines. Combien de personnes restent non marquées ?
4. Prends un des non marqués : peux-tu inventer un groupe où cette personne est $Z$ et où toutes les réponses déjà données sont vraies ?

## Solution

**a)** Oui. Voici une stratégie. Le journaliste choisit deux personnes $A$ et $B$, et demande à $A$ : « Connaissez-vous $B$ ? ».

- Si la réponse est « oui », alors $B$ n'est pas $Z$ (car quelqu'un connaît $B$).
- Si la réponse est « non », alors $A$ n'est pas $Z$ (car $Z$ connaît tout le monde).

Dans les deux cas, une personne est éliminée avec une seule question. On recommence avec deux personnes non éliminées, et ainsi de suite. Chaque question élimine une personne ; après $n - 1$ questions, il ne reste qu'une personne : c'est $Z$. Le journaliste trouve donc $Z$ en $n - 1$ questions, ce qui est moins que $n$.

**b)** Le nombre minimal est $n - 1$. D'après a), $n - 1$ questions suffisent ; montrons qu'il en faut au moins $n - 1$.

Supposons que le journaliste ne pose que $n - 2$ questions (ou moins) et traitons chaque question « $A$ connaît-il $B$ ? » ainsi : si la réponse est « oui », on marque $B$ ; si elle est « non », on marque $A$. Une personne marquée ne peut pas être $Z$ : soit quelqu'un la connaît, soit elle ne connaît pas quelqu'un. Chaque question marque au plus une personne, donc il reste au moins deux personnes non marquées.

Soit $X$ l'une d'elles. Imaginons ce groupe : $X$ connaît tout le monde ; parmi les autres personnes, personne n'en connaît aucune, **sauf** les connaissances déjà annoncées par une réponse « oui » (que l'on garde). Vérifions que toutes les réponses déjà données restent vraies.

- Une réponse « oui » à « $A$ connaît-il $B$ ? » : on a gardé cette connaissance.
- Une réponse « non » à « $A$ connaît-il $B$ ? » : alors $A$ est marqué, donc $A \ne X$ ; or seul $X$ connaissait tout le monde, et les autres ne connaissent que ceux des « oui », donc $A$ ne connaît pas $B$ ici non plus.

Dans ce groupe, $X$ connaît tout le monde et personne ne connaît $X$ (une connaissance de $X$ ne figurerait que dans un « oui », qui aurait marqué $X$). Donc $X$ est $Z$. Le même raisonnement vaut pour l'autre personne non marquée. Avec les mêmes réponses, chacune des deux pourrait être $Z$ : le journaliste ne peut pas conclure.

**Conclusion.** Il faut $n - 1$ questions au minimum, et $n - 1$ suffisent.
