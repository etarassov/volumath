---
id: "41329"
title: "Cent nombres qui ne varient que de 1 et contiennent un 3"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [denombrement, suites, bijection, complementaire]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65118 ; Всероссийская олимпиада по математике, 2014/2015, региональный этап, 9 класс, задача 9.8 (автор Богданов И.И.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65118"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65118.html"
---

## Statement

Pierre veut écrire toutes les suites de $100$ entiers strictement positifs qui vérifient les deux
conditions suivantes :

- le nombre $3$ apparaît au moins une fois dans la suite ;
- deux termes consécutifs diffèrent d'au plus $1$.

Par exemple, $2, 3, 3, 4, 5, \ldots$ est permise, mais $1, 3, \ldots$ ne l'est pas.
Combien de suites Pierre doit-il écrire ?

## Hints

1. Essaie avec des suites de $2$ termes, puis de $3$ termes, et cherche le nombre de suites.
2. Regarde les **différences** entre un terme et le suivant : chacune ne peut valoir que $-1$, $0$ ou $1$.
   Combien y a-t-il de suites de différences possibles ?
3. Une suite de différences étant fixée, on obtient toutes les suites correspondantes en décalant
   tous les termes du même nombre. Combien d'entre elles ont leur plus petit terme égal à $1$, $2$ ou $3$ ?
4. Il reste à enlever les suites dont le plus petit terme est au plus $3$ mais qui ne contiennent pas $3$.
   Quels nombres peuvent-elles contenir ?

## Solution

Faisons le calcul pour des suites de $n$ termes, avec $n = 100$ à la fin. Appelons **sage** une
suite d'entiers strictement positifs dont deux termes consécutifs diffèrent d'au plus $1$.

**Les différences.** À une suite sage $a_1, a_2, \ldots, a_n$, associons la suite de ses différences
$b_i = a_{i+1} - a_i$, pour $i = 1, \ldots, n-1$. Chaque $b_i$ vaut $-1$, $0$ ou $1$, donc il y a au
plus $3^{n-1}$ suites de différences.

**Retrouver la suite.** Fixons une suite de différences. Les suites sages qui lui correspondent se
déduisent les unes des autres en ajoutant le même entier à tous les termes (c'est le premier terme
$a_1$ qui décide de tout). Parmi elles, il y en a exactement une dont le plus petit terme vaut $1$,
une dont le plus petit terme vaut $2$ et une dont le plus petit terme vaut $3$. Il y a donc
$$3 \times 3^{n-1} = 3^n$$
suites sages dont le plus petit terme est au plus $3$.

**Enlever les intruses.** Une suite qui contient $3$ a un plus petit terme au plus $3$ : toutes les
suites cherchées sont dans notre liste de $3^n$ suites. Mais la liste contient aussi des suites sans $3$.
Soit une telle suite, de plus petit terme au plus $3$. Elle ne peut pas contenir à la fois un terme
inférieur à $3$ et un terme supérieur à $3$ : pour passer de l'un à l'autre en avançant de $1$ au plus
à chaque pas, il faudrait s'arrêter sur $3$. Comme son plus petit terme est au plus $3$ et qu'elle ne
contient pas $3$, tous ses termes sont donc inférieurs à $3$ : elle n'est faite que de $1$ et de $2$.

Réciproquement, toute suite de $1$ et de $2$ est sage, a son plus petit terme au plus $3$, et ne
contient pas $3$. Il y a $2^n$ telles suites.

**Conclusion.** Pierre doit écrire $3^n - 2^n$ suites, soit pour $n = 100$ :
$$3^{100} - 2^{100}.$$
