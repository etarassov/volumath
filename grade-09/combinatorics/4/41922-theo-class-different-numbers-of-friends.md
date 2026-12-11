---
id: "41922"
title: "Vingt-cinq camarades, vingt-cinq nombres d'amis différents"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, degre, amities, principe-extremal, recurrence, construction]
adapted_from: null
see_also: ["4420", "41921"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98170 ; Турнир городов, 14-й (1992/1993), весенний тур, основной вариант, 8-9 класс, задача 4 (auteur Токарев С.И.) ; le cas de 28 camarades est la задача 107986 (Московская математическая олимпиада, 56-я, 1993, 9 класс, задача 4)"
  url: "https://problems.ru/view_problem_details_new.php?id=98170"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98170.html"
---

## Statement

La classe de Théo compte $26$ élèves, Théo compris. L'amitié est réciproque. Théo a remarqué que ses $25$ camarades de classe ont tous un nombre **différent** d'amis dans la classe.

Combien d'amis Théo a-t-il ?

## Hints

1. Il y a $26$ personnes dans la classe en comptant Théo. Quelles valeurs peut prendre le nombre d'amis d'une personne ? Combien de valeurs différentes faut-il pour les $25$ camarades ?
2. Peut-il y avoir à la fois quelqu'un qui est ami avec tout le monde et quelqu'un qui n'a aucun ami ?
3. Regarde le camarade le plus populaire et le camarade le moins populaire. Sont-ils amis de Théo ?
4. Retire ces deux camarades : que devient le nombre d'amis de chacun des autres ?
5. Pour montrer que les deux réponses sont possibles, numérote les $26$ personnes de $1$ à $26$ et dis que $i$ et $j$ sont amis quand $i + j > 26$.

## Solution

**La réponse : $12$ ou $13$ amis, et les deux cas peuvent se produire.**

**Une étape.** Considérons un groupe de $c$ camarades (avec $c$ impair) et Théo, soit $c + 1$ personnes, où les $c$ camarades ont des nombres d'amis **différents** dans le groupe. Une personne a entre $0$ et $c$ amis dans le groupe : cela fait $c + 1$ valeurs possibles, pour $c$ camarades. Il manque donc exactement une valeur. Mais $0$ et $c$ ne peuvent pas apparaître ensemble : quelqu'un qui est ami avec tout le monde ne peut pas coexister avec quelqu'un qui n'a aucun ami. La valeur manquante est donc $0$ ou $c$.

- Si elle est $0$ : les nombres d'amis des camarades sont $1, 2, \ldots, c$. Le camarade $A$ qui en a $c$ est ami avec tout le monde, et le camarade $B$ qui en a $1$ n'a que $A$ pour ami.
- Si elle est $c$ : les nombres sont $0, 1, \ldots, c - 1$. Le camarade $A$ qui en a $c - 1$ est ami avec tout le monde sauf $B$, qui n'a aucun ami.

Dans les deux cas, $A$ est **ami de Théo** et $B$ ne l'est pas. De plus, tous les autres membres du groupe, Théo compris, sont amis avec $A$ et pas avec $B$ : chacun a exactement **un ami de moins** une fois que $A$ et $B$ sont retirés.

**On répète.** Retirons $A$ et $B$. Il reste Théo et $c - 2$ camarades, dont les nombres d'amis (dans le groupe restant) sont encore tous différents, puisqu'ils ont tous baissé de $1$. On recommence avec $c - 2$ camarades. À chaque étape, Théo perd un ami, celui qui est ami avec tout le monde.

On commence avec $c = 25$ camarades. Après $12$ étapes, il ne reste que Théo et un camarade $C$ ($25 - 2 \times 12 = 1$). Théo a eu $12$ amis parmi les camarades retirés, et il est ou n'est pas ami avec $C$ : il a donc $12$ ou $13$ amis.

**Les deux cas existent.** Numérotons les $26$ personnes de $1$ à $26$, et disons que $i$ et $j$ (différents) sont amis quand $i + j > 26$. La personne numéro $i$ a $i$ amis si $i \leq 13$ et $i - 1$ amis si $i \geq 14$. La personne $13$ a $13$ amis, la personne $14$ en a $13$ aussi, et toutes les autres ont des nombres d'amis tous différents : $1, \ldots, 12$ pour $i = 1, \ldots, 12$ et $14, \ldots, 25$ pour $i = 15, \ldots, 26$. En prenant la personne $13$ pour Théo, ses $25$ camarades ont donc des nombres d'amis tous différents, et Théo a $13$ amis.

Pour $12$ amis, on garde les mêmes personnes et on dit que $i$ et $j$ sont amis quand $i + j \leq 26$ : chacun a alors $25$ moins son ancien nombre d'amis, et Théo en a $12$.

**Conclusion.** Théo a $12$ ou $13$ amis, et chacun de ces deux cas est possible.

## Going further

Avec **28** camarades au lieu de $25$, le même raisonnement donne $14$ étapes qui retirent chacune un ami de Théo, et il ne reste que Théo à la fin : Théo a toujours exactement $14$ amis. Combien de camarades reste-t-il à la fin ? Pourquoi le résultat est-il unique ici alors qu'il y avait deux cas avec $25$ ?
