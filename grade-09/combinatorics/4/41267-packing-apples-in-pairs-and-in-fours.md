---
id: "41267"
title: "Des pommes à mettre par deux et par quatre dans des sachets"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [appariement, ordre, majoration, construction, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109923 ; Всероссийская олимпиада по математике, 1997 (окружной этап, 9-й класс), задача 97.4.9.3 (автор: Шаповалов А.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=109923"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109923.html"
---

## Statement

1. On a $300$ pommes, dont deux quelconques ont des masses dont le rapport est au plus $2$ (la plus lourde pèse au plus le double de la plus légère). Montrer qu'on peut les mettre dans des sachets de **deux** pommes de façon que, pour deux sachets quelconques, le rapport de leurs masses soit au plus $1{,}5$.
2. On a $300$ pommes, dont deux quelconques ont des masses dont le rapport est au plus $3$. Montrer qu'on peut les mettre dans des sachets de **quatre** pommes de façon que, pour deux sachets quelconques, le rapport de leurs masses soit au plus $1{,}5$.

## Hints

1. Range les pommes de la plus légère à la plus lourde. Pour que les sachets soient équilibrés, il vaut mieux associer une très légère à une très lourde. Essaie d'associer la pomme numéro $k$ à la pomme numéro $301 - k$.
2. Pour deux sachets, on a des masses $a \leq b \leq c \leq d$ : un sachet contient $a$ et $d$, l'autre $b$ et $c$. Compare $a + d$ et $b + c$ en utilisant l'hypothèse $d \leq 2a$.
3. Pour la question 2, regroupe d'abord les pommes par paires comme en 1 : quel est alors le rapport des masses de deux paires ? Puis traite chaque paire comme une « pomme ».

## Solution

**1.** Numérotons les pommes de la plus légère à la plus lourde, par masses croissantes, et mettons dans le sachet numéro $k$ ($1 \leq k \leq 150$) les pommes $k$ et $301 - k$.

Prenons deux sachets. Leurs quatre pommes ont pour masses $a \leq b \leq c \leq d$, et le premier sachet contient la plus légère $a$ et la plus lourde $d$, l'autre contient $b$ et $c$ (les pommes numérotées de façon « emboîtée »). Par hypothèse $d \leq 2a$.

- Le sachet $\{a, d\}$ pèse au plus $1{,}5$ fois le sachet $\{b, c\}$ : $a + d \leq a + 2a = 3a \leq 3b \leq 1{,}5\,(b + c)$, car $a \leq b$ et $b + c \geq 2b$.
- Le sachet $\{b, c\}$ pèse au plus $1{,}5$ fois le sachet $\{a, d\}$ : comme $b \leq c \leq d \leq 2a$, on a $b + c \leq 2a + d \leq 1{,}5\,a + 1{,}5\,d$, car $0{,}5\,a \leq 0{,}5\,d$.

Le rapport de deux sachets est donc au plus $1{,}5$.

**2.** Formons d'abord $150$ paires comme dans la question 1 ; pour deux paires $\{a, d\}$ et $\{b, c\}$ avec $a \leq b \leq c \leq d$ comme ci-dessus, et cette fois $d \leq 3a$ :

- $a + d \leq 4a \leq 2b + 2c$ ;
- $b + c \leq 3a + d \leq 2a + 2d$, car $b \leq c \leq d \leq 3a$ donne $b + c \leq 3a + d$, et $a \leq d$.

Les masses de deux paires quelconques ont donc un rapport au plus $2$. On applique alors la question 1 aux $150$ paires, traitées comme des « pommes » dont deux quelconques ont un rapport au plus $2$ : on les regroupe deux par deux pour former $75$ sachets de $4$ pommes dont deux quelconques ont un rapport au plus $1{,}5$. (Le raisonnement de la question 1 ne dépend pas du nombre de pommes, pourvu qu'il soit pair.)

**Les deux constructions sont possibles.**
