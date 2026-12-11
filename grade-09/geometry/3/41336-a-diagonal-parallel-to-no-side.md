---
id: "41336"
title: "Une diagonale parallèle à aucun côté"
grade: 9
theme: geometry
difficulty: 3
duration_min: 25
tags: [polygone, diagonales, double-comptage, majoration, geometrie-combinatoire]
adapted_from: null
see_also: ["41404"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79287 ; Прасолов В.В. «Задачи по планиметрии», задача 21.012 ; Московская математическая олимпиада, 1974, 9 класс, тур 2, задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=79287"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/79287.html"
---

## Statement

Démontrer que dans tout polygone convexe à $2n$ côtés (où $n \ge 2$), il existe une diagonale qui n'est
parallèle à aucun des côtés du polygone.

## Hints

1. Combien un polygone convexe à $2n$ côtés a-t-il de diagonales ?
2. Fixe un côté. Combien de diagonales peuvent lui être parallèles ? Une diagonale parallèle à ce côté
   peut-elle partir d'une extrémité du côté ? Du sommet le plus éloigné ?
3. Deux diagonales parallèles distinctes ont-elles un sommet commun ?

## Solution

**Les diagonales.** Un polygone à $2n$ côtés a $\dfrac{2n(2n-3)}{2} = n(2n-3)$ diagonales
(chaque sommet en voit $2n - 3$, et chaque diagonale est comptée deux fois). On suppose, comme il se
doit pour un polygone convexe, que trois sommets ne sont jamais alignés.

**Les diagonales parallèles à un côté donné.** Fixons un côté $s = AB$. Parmi les $2n - 2$ autres sommets,
choisissons le sommet $F$ le plus éloigné de la droite $(AB)$. Une diagonale parallèle à $AB$ ne
peut pas :

- partir de $A$ ou de $B$ : la parallèle à $(AB)$ passant par $A$ est la droite $(AB)$ elle-même, qui ne
  contient aucun autre sommet ;
- partir de $F$ : la parallèle à $(AB)$ passant par $F$ a tout le polygone d'un même côté. Elle ne contient
  que le sommet $F$, ou bien deux sommets qui forment un côté du polygone ; jamais une diagonale.

Les diagonales parallèles à $AB$ utilisent donc seulement les $2n - 3$ sommets restants. De plus, deux
diagonales parallèles distinctes n'ont aucun sommet commun : sinon elles seraient sur une même droite et
il y aurait trois sommets alignés. Avec $2n - 3$ sommets, on forme au plus $n - 2$ paires disjointes.
Chaque côté a donc au plus $n - 2$ diagonales parallèles.

**Comptage.** Comme il y a $2n$ côtés, le nombre de diagonales parallèles à au moins un côté est au plus
$$2n\,(n-2) = 2n^2 - 4n.$$
Mais le polygone a $n(2n-3) = 2n^2 - 3n$ diagonales, et $2n^2 - 4n < 2n^2 - 3n$.

**Conclusion.** Il reste au moins une diagonale qui n'est parallèle à aucun côté.
