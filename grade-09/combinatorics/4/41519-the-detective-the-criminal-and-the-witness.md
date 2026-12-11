---
id: "41519"
title: "Le détective, le criminel et le témoin"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [construction, algorithme, denombrement, principe-multiplicatif]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 66096 ; Московская математическая олимпиада, 80-я (2017), 11 класс, задача 3 (автор Косухин О.Н.)"
  url: "https://problems.ru/view_problem_details_new.php?id=66096"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/66096.html"
---

## Statement

Un détective enquête sur un crime. Quatre-vingts personnes sont impliquées ; parmi elles, un criminel et un témoin du crime (mais on ne sait pas qui est qui). Chaque jour, le détective peut convoquer une ou plusieurs de ces $80$ personnes. Si le témoin fait partie des personnes convoquées, et le criminel n'en fait pas partie, alors le témoin dénonce le criminel.

Le détective peut-il être sûr de résoudre l'enquête en $12$ jours ?

## Hints

1. Quelle propriété doivent avoir deux jours de convocation pour que, quels que soient le témoin et le criminel, il y ait un jour où le témoin est convoqué mais pas le criminel ?
2. Chercher à numéroter les $80$ personnes par un code. Pourquoi $80 = 3^4 - 1$ est-il un nombre intéressant ?
3. Numéroter les suspects avec des nombres à quatre chiffres écrits en base $3$ (chiffres $0$, $1$, $2$), de $0001$ à $2222$. Lister les $12$ conditions « le $k$-ième chiffre vaut $c$ ».

## Solution

**Réponse : oui.**

**Le code.** On numérote les $80$ personnes avec les nombres à quatre chiffres en base $3$ (chaque chiffre vaut $0$, $1$ ou $2$), de $0001$ à $2222$ ; en tout $3^4 - 1 = 80$ nombres (on exclut $0000$). Chaque personne reçoit un numéro $abcd$ distinct.

**Le plan.** Il y a $12$ conditions possibles de la forme « le $k$-ième chiffre du numéro vaut $c$ », avec $k \in \{1, 2, 3, 4\}$ (le rang) et $c \in \{0, 1, 2\}$ (la valeur) : $4 \times 3 = 12$. Le jour numéro $i$, le détective convoque exactement les personnes dont le numéro vérifie la $i$-ème condition.

**Pourquoi ça marche.** Le témoin et le criminel sont deux personnes différentes, donc leurs numéros diffèrent en au moins un rang $k$. Soit $c$ le chiffre du témoin à ce rang : le criminel a un chiffre différent. Le jour où la condition « le $k$-ième chiffre vaut $c$ » est utilisée, le témoin est convoqué et pas le criminel. Il dénonce alors le criminel.

**Conclusion.** En $12$ jours, le détective est certain de résoudre l'enquête.
