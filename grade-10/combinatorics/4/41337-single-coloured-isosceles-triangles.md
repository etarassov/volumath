---
id: "41337"
title: "Triangles isocèles d'une seule couleur"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [double-comptage, polygone, triangles, coloriage, invariant]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109560 ; Всероссийская олимпиада по математике, 1994, заключительный этап, 10 класс, задача 94.5.10.4 (автор Тамаркин Д.)"
  url: "https://problems.ru/view_problem_details_new.php?id=109560"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109560.html"
---

## Statement

Dans un polygone régulier à $6n + 1$ côtés, on colorie en rouge $K$ sommets et en bleu tous les autres.

Démontrer que le nombre de triangles isocèles dont les trois sommets sont de la même couleur ne dépend
que de $K$, et non de la façon de choisir les sommets rouges. (Les sommets des triangles sont des
sommets du polygone.)

## Hints

1. Appelle **segment** un côté ou une diagonale du polygone. Dans combien de triangles isocèles un
   segment donné peut-il se trouver ?
2. Y a-t-il des triangles équilatéraux ?
3. Classe les triangles selon leurs couleurs : trois rouges, deux rouges et un bleu, etc. Combien de
   segments rouge-rouge, rouge-bleu, bleu-bleu un triangle de chaque type possède-t-il ?
4. Compte les paires (segment, triangle qui le contient) de trois façons.

## Solution

Posons $N = 6n + 1$ et $M = N - K$ (nombre de sommets bleus).

**Chaque segment est dans exactement trois triangles isocèles.** Un triangle équilatéral inscrit dans le
polygone exigerait que $3$ divise $N$ (ses sommets seraient équidistants autour du polygone) : ce n'est pas
le cas, car $N$ est de reste $1$ dans la division par $3$. Il n'y a donc pas de triangle équilatéral, et
un triangle isocèle a un seul sommet principal. Soit $AB$ un segment.

- Si $AB$ est la base, le sommet principal est sur la médiatrice de $AB$, qui est un axe de symétrie du
  polygone ; comme $N$ est impair, cet axe passe par exactement un sommet.
- Si $AB$ est un côté égal, le sommet principal est $A$ ou $B$. Si c'est $A$, le troisième sommet est le
  symétrique de $B$ par rapport à l'axe du polygone qui passe par $A$ : un seul choix ; de même pour $B$.

Cela fait trois triangles, tous différents (leurs sommets principaux diffèrent).

**Les trois sortes de segments.** Il y a $\binom{K}{2}$ segments rouge-rouge, $\binom{M}{2}$ segments
bleu-bleu et $KM$ segments rouge-bleu.

**Les types de triangles.** Notons $x$, $y$, $u$, $v$ les nombres de triangles isocèles de type
rouge-rouge-rouge, bleu-bleu-bleu, rouge-rouge-bleu, rouge-bleu-bleu. Comptons les paires
(segment, triangle isocèle qui le contient), sachant qu'un segment est dans trois triangles :

- segments rouge-rouge : un triangle rouge-rouge-rouge en a $3$, un triangle rouge-rouge-bleu en a $1$, les
  autres $0$ ; donc $3\binom{K}{2} = 3x + u$ ;
- segments bleu-bleu : de même, $3\binom{M}{2} = 3y + v$ ;
- segments rouge-bleu : un triangle rouge-rouge-bleu ou rouge-bleu-bleu en a $2$ ; donc $3KM = 2u + 2v$.

**Conclusion.** On en tire
$$x + y = \binom{K}{2} - \frac{u}{3} + \binom{M}{2} - \frac{v}{3} = \binom{K}{2} + \binom{M}{2} - \frac{u+v}{3}
 = \binom{K}{2} + \binom{M}{2} - \frac{KM}{2}.$$
Le nombre $x + y$ de triangles isocèles monochromes ne dépend que de $K$ (et de $M = 6n + 1 - K$).
