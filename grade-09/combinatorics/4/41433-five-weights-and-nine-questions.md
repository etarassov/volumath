---
id: "41433"
title: "Cinq poids et neuf questions"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [permutations, majoration, strategie, ordre]
adapted_from: null
see_also: ["4025"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109718 ; Всероссийская олимпиада по математике, 2000, окружной этап, 10 класс, задача 00.5.10.4 (автор О.К. Подлипский)"
  url: "https://problems.ru/view_problem_details_new.php?id=109718"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109718.html"
---

## Statement

On a cinq poids d'apparence identique, de masses toutes différentes. On peut choisir trois d'entre eux, $A$, $B$ et $C$, et demander : « Est-il vrai que $m(A) < m(B) < m(C)$ ? » ($m(X)$ désigne la masse de $X$). On reçoit la réponse « oui » ou « non ».

Peut-on, en neuf questions, être sûr de connaître l'ordre des cinq masses ?

## Hints

1. Combien y a-t-il d'ordres possibles pour cinq masses ?
2. Pour trois poids donnés, combien d'ordres des cinq masses vérifient $m(A) < m(B) < m(C)$ ?
3. Imagine un adversaire qui répond « non » tant que cela laisse beaucoup de possibilités, puis qui choisit toujours la réponse laissant le plus de possibilités.

## Solution

Il y a $5! = 120$ ordres possibles pour les cinq masses.

**Une réponse « non » élimine peu.** Fixons trois poids $A$, $B$, $C$. Parmi les $120$ ordres, les trois masses $m(A)$, $m(B)$, $m(C)$ sont rangées de l'une des $6$ façons possibles, chacune dans le même nombre d'ordres, soit $\frac{120}{6} = 20$. Une réponse « non » élimine donc au plus $20$ ordres.

**Un adversaire.** Imaginons que les réponses soient données par un adversaire qui cherche à nous empêcher de conclure, en restant cohérent (il garde à chaque instant au moins un ordre compatible avec toutes ses réponses).

- Aux cinq premières questions, il répond « non ». Chaque réponse élimine au plus $20$ ordres, donc il en reste au moins $120 - 5 \times 20 = 20$.
- Ensuite, à chaque question, les ordres restants se partagent entre ceux qui donnent « oui » et ceux qui donnent « non ». L'adversaire choisit la réponse qui garde le plus grand des deux groupes, donc au moins la moitié des ordres restants (arrondie au-dessus).

Après la $6$e question, il reste au moins $10$ ordres ; après la $7$e, au moins $5$ ; après la $8$e, au moins $3$ ; après la $9$e, au moins $2$.

Après neuf questions, au moins deux ordres sont encore compatibles avec toutes les réponses : on ne peut pas savoir lequel est le bon.

**Non, neuf questions ne suffisent pas toujours.**
