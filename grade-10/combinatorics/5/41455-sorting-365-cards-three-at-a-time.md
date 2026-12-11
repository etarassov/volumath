---
id: "41455"
title: "Trier 365 cartes, trois à la fois"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 40
tags: [algorithme, recurrence, minimum, construction, strategie]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109833 ; Всероссийская олимпиада по математике, 2005, 5-й этап, 9 класс, задача 4 (автор М. Гарбер) ; le total donné par la source, 1845 roubles, est une erreur de calcul : la somme exacte est 1825"
  url: "https://problems.ru/view_problem_details_new.php?id=109833"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109833.html"
---

## Statement

Sur une table sont posées $365$ cartes, dont le verso porte des nombres tous différents. Pour **un euro**, Basile peut choisir trois cartes et demander à Pierre de les poser de gauche à droite dans l'ordre croissant de leurs nombres. Pierre le fait et Basile voit le résultat (il ne voit pas les nombres eux-mêmes, seulement l'ordre).

Basile peut-il, en dépensant $2\,000$ euros, être certain de ranger les $365$ cartes de gauche à droite par ordre croissant ?

## Hints

1. Il s'agit d'insérer les cartes une à une dans une rangée déjà triée. Combien d'euros faut-il pour insérer une carte dans une rangée de $L$ cartes ?
2. Un euro permet de comparer la nouvelle carte à deux cartes de la rangée. Où mettre ces deux cartes pour partager la rangée en trois parts presque égales ?
3. Démontre par récurrence sur $k$ : dans une rangée triée de moins de $3^k$ cartes, on peut insérer une carte pour au plus $k$ euros.

## Solution

**Principe.** Pour $L \geq 2$, supposons une rangée triée de $L$ cartes, où l'on veut insérer une nouvelle carte $X$. On prend deux cartes $A$ et $B$ de la rangée, qui la partagent en trois parties (avant $A$, entre $A$ et $B$, après $B$), et l'on dépense un euro sur $(X, A, B)$ : on apprend dans quelle partie se trouve $X$.

**Lemme.** Si $L \leq 3^k - 1$, on peut insérer $X$ pour au plus $k$ euros.

Récurrence sur $k$. Pour $k = 1$ : $L \leq 2$, un seul euro suffit (on trie $X$ et les cartes de la rangée, en ajoutant une carte quelconque si $L < 2$).

Pour $k \geq 2$ : on choisit $A$ et $B$ pour que les trois parties aient des tailles aussi égales que possible. Elles totalisent $L - 2$ cartes, donc chacune a au plus $\left\lceil \frac{L-2}{3} \right\rceil$ cartes, et comme $L - 2 \leq 3^k - 3$, ce nombre est au plus $3^{k-1} - 1$. Après un euro, $X$ est dans une partie d'au plus $3^{k-1} - 1$ cartes, et l'hypothèse de récurrence (avec $k - 1$) permet de l'y placer pour au plus $k - 1$ euros de plus. Au total : au plus $k$ euros.

**Calcul du coût.** Basile range les cartes une par une.

- Les trois premières : $1$ euro.
- Les cartes numéro $4$ à $9$ ($6$ cartes) : la rangée a $L \leq 8 = 3^2 - 1$ cartes, soit au plus $2$ euros chacune.
- Les cartes $10$ à $27$ ($18$ cartes) : $L \leq 26 = 3^3 - 1$, au plus $3$ euros chacune.
- Les cartes $28$ à $81$ ($54$ cartes) : au plus $4$ euros chacune.
- Les cartes $82$ à $243$ ($162$ cartes) : au plus $5$ euros chacune.
- Les cartes $244$ à $365$ ($122$ cartes) : $L \leq 364 \leq 3^6 - 1$, au plus $6$ euros chacune.

Le coût total est au plus
$$1 + 6 \times 2 + 18 \times 3 + 54 \times 4 + 162 \times 5 + 122 \times 6 = 1 + 12 + 54 + 216 + 810 + 732 = 1\,825.$$

**Oui : $1\,825$ euros suffisent, donc Basile peut y arriver avec $2\,000$ euros.**
