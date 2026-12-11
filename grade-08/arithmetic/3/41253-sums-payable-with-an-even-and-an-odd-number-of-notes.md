---
id: "41253"
title: "Payer avec un nombre pair, ou impair, de billets"
grade: 8
theme: arithmetic
difficulty: 3
duration_min: 20
tags: [parite, monnaie, disjonction-de-cas, construction]
adapted_from: null
see_also: ["41255"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78204 ; Московская математическая олимпиада, 1960 (7-й класс, 1-й тур, задача 1) ; Белорусские республиканские математические олимпиады"
  url: "https://problems.ru/view_problem_details_new.php?id=78204"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78204.html"
---

## Statement

Dans un pays imaginaire, les billets valent $1$, $3$, $5$, $10$, $25$, $50$ et $100$ florins. Trouver toutes
les sommes entières de florins qui peuvent se payer **aussi bien avec un nombre pair de billets
qu'avec un nombre impair de billets**.

## Hints

1. Pour une petite somme, regarde de quels billets on dispose : leur valeur est-elle paire ou impaire ? Que peut-on dire de la parité du nombre de billets ?
2. Pour une grande somme, essaie de payer avec des billets de $10$ et de $1$.
3. Peut-on remplacer un billet par deux autres pour changer la parité du nombre de billets ?

## Solution

**Les sommes inférieures à $10$.** Seuls les billets de $1$, $3$ et $5$ florins sont utilisables,
et ils ont tous une valeur **impaire**. Une somme de $n$ nombres impairs a la parité de $n$ : on
ne peut donc payer une somme paire qu'avec un nombre pair de billets, et une somme impaire qu'avec
un nombre impair de billets. Ces sommes ne répondent pas à la question.

**Les sommes d'au moins $10$ florins.** Une telle somme $S$ s'écrit $S = 10q + r$ avec $q \geq 1$ et
$0 \leq r \leq 9$. On peut la payer avec $q$ billets de $10$ et $r$ billets de $1$ : au moins un
billet de $10$ est utilisé.

- Si ce paiement utilise un nombre pair de billets, on remplace un billet de $10$ par **deux billets de $5$**. Le nombre de billets augmente de $1$, il devient impair.
- S'il en utilise un nombre impair, le même remplacement le rend pair.

Dans les deux cas, on obtient un paiement de l'autre parité.

**Toutes les sommes d'au moins $10$ florins, et elles seules, se paient à la fois avec un nombre pair
et avec un nombre impair de billets.**
