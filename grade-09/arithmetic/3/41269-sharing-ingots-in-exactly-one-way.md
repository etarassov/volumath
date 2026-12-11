---
id: "41269"
title: "Un partage des lingots qui ne se fait que d'une façon"
grade: 9
theme: arithmetic
difficulty: 3
duration_min: 30
tags: [equation-diophantienne, divisibilite, maximum, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78604 ; Московская математическая олимпиада, 1967 (8-й класс, 1-й тур, задача 5)"
  url: "https://problems.ru/view_problem_details_new.php?id=78604"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78604.html"
---

## Statement

Un mécène distribue des lingots d'or. Se présentent $28$ membres d'un club et $37$ personnes qui n'en
sont pas membres. Il donne **le même nombre de lingots à chaque membre du club**, et **le même nombre
de lingots à chaque non-membre** ; chaque personne reçoit au moins un lingot, et tous les lingots
sont distribués. On constate qu'il n'y a **qu'une seule façon** de faire cette distribution.

Quel est le plus grand nombre de lingots que le mécène a pu avoir ?

## Hints

1. Si chaque membre reçoit $a$ lingots et chaque non-membre $b$ lingots, que vaut le nombre total $N$ de lingots ?
2. Existe-t-il une autre distribution si $a > 37$ ? Si $b > 28$ ? Cherche à transférer des lingots d'un groupe à l'autre sans changer le total : combien faut-il en déplacer ?
3. Que peut-on dire de $a$ et de $b$, alors, quand la distribution est unique ? Donne une borne sur $N$, puis montre qu'elle est atteinte.

## Solution

Soit $a$ le nombre de lingots de chaque membre et $b$ celui de chaque non-membre ($a, b \geq 1$). Le
nombre total de lingots est
$$N = 28a + 37b .$$

**Une distribution voisine.** Si $a \geq 38$, la distribution $(a - 37, b + 28)$ convient aussi : $a - 37 \geq 1$,
et le total ne change pas, car $28 \times 37 = 37 \times 28$. Elle est différente de $(a, b)$ : il y aurait donc au
moins deux distributions. De même, si $b \geq 29$, la distribution $(a + 37, b - 28)$ convient aussi.

Comme la distribution est unique, on a $a \leq 37$ et $b \leq 28$. Alors
$$N = 28a + 37b \leq 28 \times 37 + 37 \times 28 = 2072 .$$

**Cette borne est atteinte.** Pour $N = 2072$, la distribution $a = 37$, $b = 28$ convient. Y en a-t-il une autre ?
Si $28a' + 37b' = 2072$, alors $28(a' - 37) = 37(28 - b')$. Comme $28$ et $37$ n'ont pas de diviseur commun
(ils sont premiers entre eux), $37$ divise $a' - 37$, donc $a'$ est un multiple de $37$ : $a' = 37$ ou
$a' \geq 74$. Si $a' \geq 74$, alors $28a' \geq 2072$ et $b' \leq 0$, c'est exclu. Donc $a' = 37$ et $b' = 28$ :
la distribution est unique.

**Le mécène a pu avoir au plus $2072$ lingots.**
