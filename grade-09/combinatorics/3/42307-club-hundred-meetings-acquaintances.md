---
id: "42307"
title: "Cent séances de club, et autant de connaissances que de séances"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, minimum, majoration, construction, ensembles]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67312 ; Московская математическая олимпиада, 87-я, 2024, 10 класс, задача 3 (Автор: Метелев Д.)"
  url: "https://problems.ru/view_problem_details_new.php?id=67312"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/67312.html"
---

## Statement

Au début de l'année, $n$ élèves qui ne se connaissent pas s'inscrivent à un club de mathématiques. Pendant l'année, le club tient $100$ séances, et à chaque séance vient au moins un élève. Deux élèves **font connaissance** s'il existe au moins une séance à laquelle ils ont tous les deux assisté.

À la fin de l'année, on constate que **chaque élève connaît au moins autant d'élèves qu'il a assisté de séances**.

Quelle est la plus petite valeur possible de $n$ ?

## Hints

1. Regardez l'élève le plus assidu : il a assisté à $k$ séances. Combien de séances au plus les $n$ élèves couvrent-ils ensemble en fonction de $k$ ?
2. Combien de personnes cet élève peut-il connaître au maximum ?
3. Pour la construction, pensez à une séance où tout le monde vient, puis à des séances où les élèves viennent un par un.

## Solution

**Réponse : $n = 11$.**

**Il faut $n \geq 11$.** Soit $k$ le plus grand nombre de séances auxquelles un même élève a assisté. Chaque élève assiste à au plus $k$ séances, et chacune des $100$ séances est suivie par au moins un élève : on compte donc au moins $100$ présences, au plus $n \times k$ en tout, d'où $nk \geq 100$.

Cet élève a assisté à $k$ séances et, par hypothèse, connaît au moins $k$ autres élèves. Il y a donc au moins $k + 1$ élèves dans le club : $n \geq k + 1$, c'est-à-dire $k \leq n - 1$. En reportant dans $nk \geq 100$ : $n(n - 1) \geq 100$. Or $10 \times 9 = 90 < 100$, alors que $11 \times 10 = 110 \geq 100$ : on a bien $n \geq 11$.

**$n = 11$ est possible.** Numérotons les élèves de $1$ à $11$. À la première séance, les $11$ élèves viennent. Les $99$ séances restantes sont réparties en $11$ groupes de $9$ séances, et l'élève $i$ vient seulement aux $9$ séances du groupe $i$ (il vient seul à ces séances). Chaque élève a donc assisté à $1 + 9 = 10$ séances, et chaque séance a au moins un élève. Comme tous les élèves se sont retrouvés à la première séance, chacun connaît les $10$ autres : $10 \geq 10$, la condition est vérifiée.
