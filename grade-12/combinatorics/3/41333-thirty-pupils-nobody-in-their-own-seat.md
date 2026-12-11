---
id: "41333"
title: "Trente élèves, personne à sa place"
grade: 12
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, inclusion-exclusion, permutations, derangements, coefficients-binomiaux]
adapted_from: null
see_also: ["4019"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60441 ; Алфутова Н.Б., Устинов А.В. «Алгебра и теория чисел», МЦНМО, 2002, задача 02.107"
  url: "https://problems.ru/view_problem_details_new.php?id=60441"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60441.html"
---

## Statement

Une classe compte $30$ élèves. De combien de façons peuvent-ils se rasseoir (chaque élève prend une
place, les $30$ places étant occupées) de sorte que **personne** ne se retrouve sur sa place
d'origine ?

Donne le résultat sous la forme d'une somme, puis explique pourquoi il est le nombre entier le plus
proche de $30!/e$.

## Hints

1. Il y a $30!$ façons de rasseoir les élèves sans condition. Compte plutôt le contraire : celles où
   **au moins un** élève retrouve sa place.
2. Soit $A_k$ l'ensemble des placements où l'élève $k$ est à sa place. Combien d'éléments a une
   intersection de $m$ de ces ensembles ?
3. Applique la formule d'inclusion-exclusion.

## Solution

Notons $A_k$ l'ensemble des façons de rasseoir la classe où l'élève $k$ est à sa propre place.

**Intersections.** Si $m$ élèves précis sont à leur place, les $30 - m$ autres peuvent se placer
librement sur les $30 - m$ places restantes : l'intersection de $m$ ensembles $A_k$ contient
$(30 - m)!$ éléments. Il y a $\binom{30}{m}$ façons de choisir ces $m$ ensembles.

**Inclusion-exclusion.** Le nombre de placements où au moins un élève retrouve sa place est
$$|A_1 \cup \cdots \cup A_{30}| = \binom{30}{1}\,29! - \binom{30}{2}\,28! + \binom{30}{3}\,27! - \cdots - \binom{30}{30}\,0!.$$
Or $\binom{30}{m}\,(30 - m)! = \dfrac{30!}{m!}$. Le nombre cherché, obtenu en retirant ce total des $30!$
placements, est donc
$$30! - \frac{30!}{1!} + \frac{30!}{2!} - \frac{30!}{3!} + \cdots + \frac{30!}{30!}
 = 30!\left(1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \cdots + \frac{1}{30!}\right).$$

**Valeur.** Le calcul donne $97\,581\,073\,836\,835\,777\,732\,377\,428\,235\,481$ façons.

**Pourquoi $30!/e$.** La parenthèse est le début de la somme $\dfrac{1}{0!} - \dfrac{1}{1!} + \dfrac{1}{2!} - \cdots$
qui vaut $e^{-1}$. L'erreur commise en s'arrêtant au terme de rang $30$ est inférieure au premier terme
oublié, $\dfrac{1}{31!}$. Après multiplication par $30!$, l'écart avec $30!/e$ est inférieur à $\dfrac{1}{31}$,
très petit devant $\dfrac12$ : le nombre cherché, qui est un entier, est l'entier le plus proche de $30!/e$.

**Conclusion.** Il y a $30!\displaystyle\sum_{m=0}^{30} \frac{(-1)^m}{m!}$ façons, soit environ $30!/e$.
