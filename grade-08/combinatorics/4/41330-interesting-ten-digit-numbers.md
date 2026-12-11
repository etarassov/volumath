---
id: "41330"
title: "Les nombres intéressants à dix chiffres"
grade: 8
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [denombrement, chiffres, divisibilite, principe-multiplicatif, paires]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109952 ; Всероссийская олимпиада по математике, 1998, окружной этап, 9 класс, задача 98.4.9.3 (авторы Рубанов И.С., Воронецкий А.)"
  url: "https://problems.ru/view_problem_details_new.php?id=109952"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109952.html"
---

## Statement

On dit qu'un nombre de dix chiffres est **intéressant** s'il est divisible par $11111$ et si ses dix
chiffres sont tous différents. Combien y a-t-il de nombres intéressants ?

## Hints

1. Les dix chiffres sont tous différents : quelle est leur somme ? Que dire de la divisibilité par $9$ ?
2. Un nombre divisible par $9$ et par $11111$ est divisible par $99999$.
3. Écris le nombre comme $10^5 A + B$, où $A$ est formé des cinq premiers chiffres et $B$ des cinq
   derniers. Que vaut $A + B$ ?
4. Une fois les cinq premiers chiffres choisis, les cinq derniers sont imposés. Quels choix sont
   autorisés pour les cinq premiers ?

## Solution

**Divisibilité par $99999$.** Les dix chiffres sont tous différents : ce sont donc $0, 1, \ldots, 9$
dans un certain ordre, et leur somme est $45$. Le nombre est divisible par $9$. Comme $11111$ n'est
pas divisible par $3$, un nombre divisible à la fois par $9$ et par $11111$ est divisible par
$9 \times 11111 = 99999$.

**Deux moitiés.** Notons $A$ le nombre formé des cinq premiers chiffres, $B$ celui formé des cinq
derniers ($B$ peut commencer par des zéros). Le nombre est
$$N = 100000\,A + B = 99999\,A + (A + B).$$
Il est divisible par $99999$ si et seulement si $A + B$ l'est. Or $A > 0$ et $A + B < 2 \times 99999$,
donc $A + B = 99999$.

**Les chiffres se complètent à $9$.** L'égalité $A + B = 99999$ force chaque colonne à donner $9$.
En effet, pour les unités, la somme de deux chiffres vaut au plus $18$ et se termine par $9$ : elle
vaut $9$ exactement, sans retenue. On recommence avec les dizaines, etc. Ainsi, si $a_1 a_2 a_3 a_4 a_5$
sont les cinq premiers chiffres, les cinq derniers sont $9 - a_1, 9 - a_2, \ldots, 9 - a_5$ (dans cet ordre).

Réciproquement, si les cinq derniers chiffres sont les compléments à $9$ des cinq premiers, alors
$A + B = 99999$ et $N = 99999\,(A + 1)$ est divisible par $99999$, donc par $11111$.

**Choisir les cinq premiers chiffres.** Il faut que les dix chiffres soient différents. Rangeons les
chiffres en cinq paires de somme $9$ : $\{0, 9\}$, $\{1, 8\}$, $\{2, 7\}$, $\{3, 6\}$, $\{4, 5\}$.
Les cinq premiers chiffres doivent venir de cinq paires différentes : sinon un chiffre et son
complément seraient tous deux dans les cinq premiers, et son complément apparaîtrait deux fois.
Et si les cinq premiers chiffres viennent de cinq paires différentes, les compléments donnent les
cinq autres chiffres, tous différents. On compte donc :

- premier chiffre : $9$ choix (tout sauf $0$) ;
- deuxième chiffre : $8$ choix (on exclut le premier chiffre et son complément) ;
- troisième chiffre : $6$ choix ;
- quatrième chiffre : $4$ choix ;
- cinquième chiffre : $2$ choix.

**Conclusion.** Il y a $9 \times 8 \times 6 \times 4 \times 2 = 3456$ nombres intéressants.
