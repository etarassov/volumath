---
id: "41453"
title: "Lignes brisées fermées passant par toutes les lignes d'un quadrillage"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [denombrement, permutations, quadrillage, bijection]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78503 ; Московская математическая олимпиада, 26-я (1963), 10 класс, 2-й тур, задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=78503"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78503.html"
---

## Statement

Sur une feuille, on trace un quadrillage de $n$ droites horizontales et $n$ droites verticales ($n \geq 2$).

Combien peut-on tracer de lignes brisées fermées à $2n$ côtés, le long des droites du quadrillage, qui passent par **toutes** les droites horizontales et **toutes** les droites verticales ?

## Hints

1. Une ligne brisée à $2n$ côtés qui passe par les $2n$ droites a exactement un côté sur chaque droite. Que dire de deux côtés consécutifs ?
2. Les côtés sont donc alternativement verticaux et horizontaux. Décris la ligne en notant dans quel ordre elle suit les colonnes et les lignes.
3. Une même ligne brisée peut se décrire de plusieurs façons (point de départ, sens de parcours). Combien ?

## Solution

Deux côtés consécutifs ont un sommet commun, donc ils ne peuvent pas être sur deux droites parallèles différentes : s'ils étaient tous deux horizontaux, ils seraient sur la même droite, qui porterait deux côtés. Or chacune des $2n$ droites porte exactement un côté ($2n$ côtés pour $2n$ droites, toutes utilisées). Les côtés sont donc **alternativement verticaux et horizontaux**.

**Description.** Choisissons un côté vertical pour commencer et un sens de parcours. On note $c_1$ la colonne de ce côté, puis $r_1$ la ligne du côté horizontal suivant, $c_2$ la colonne du côté vertical suivant, $r_2$, ..., jusqu'à $c_n, r_n$, après quoi on revient sur $c_1$. Les colonnes $c_1, \ldots, c_n$ sont toutes différentes, ainsi que les lignes $r_1, \ldots, r_n$ : ce sont deux permutations des $n$ colonnes et des $n$ lignes. Réciproquement, deux telles permutations déterminent la ligne brisée, dont les sommets sont les points $(c_i, r_i)$ et $(c_{i+1}, r_i)$, et c'est bien une ligne brisée fermée à $2n$ côtés qui passe par toutes les droites.

Il y a donc $n! \times n!$ descriptions.

**Chaque ligne brisée est décrite plusieurs fois.** On peut la décrire en commençant par n'importe lequel de ses $n$ côtés verticaux, et en la parcourant dans l'un des deux sens : $n \times 2 = 2n$ descriptions. Ces $2n$ descriptions sont toutes différentes, car les colonnes $c_i$ sont distinctes.

Le nombre de lignes brisées est donc
$$\frac{n!\,n!}{2n} = \frac{n!\,(n-1)!}{2}.$$

Vérification : pour $n = 2$, on trouve $\frac{2 \times 1}{2} = 1$ : le seul rectangle. Pour $n = 3$, on trouve $\frac{6 \times 2}{2} = 6$.

**Il y a $\dfrac{n!\,(n-1)!}{2}$ lignes brisées.**
