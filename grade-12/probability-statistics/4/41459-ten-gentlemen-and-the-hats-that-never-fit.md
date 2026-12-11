---
id: "41459"
title: "Dix messieurs et leurs chapeaux"
grade: 12
theme: probability-statistics
difficulty: 4
duration_min: 30
tags: [probabilite, recurrence, denombrement, probabilites-totales]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65779"
  url: "https://problems.ru/view_problem_details_new.php?id=65779"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65779.html"
---

## Statement

Chaque vendredi, dix messieurs arrivent à un club et remettent leur chapeau au portier. Chaque chapeau va exactement à son propriétaire, et il n'y a pas deux chapeaux de même taille.

Les messieurs repartent un par un, dans un ordre aléatoire. Pour chaque monsieur, le portier essaie sur sa tête un chapeau pris au hasard parmi ceux qui restent. Si le chapeau lui va ou est trop grand (il « rentre »), le monsieur s'en va avec ce chapeau. S'il est trop petit, le portier essaie un autre chapeau pris au hasard parmi ceux qui restent. Si tous les chapeaux qui restent sont trop petits, le monsieur rentre chez lui tête nue.

Quelle est la probabilité que, ce vendredi, il ne reste **aucun** chapeau chez le portier ?

## Hints

1. Numérote les messieurs de $1$ à $n$ dans l'ordre croissant de la taille de leur chapeau. Si tous les chapeaux sont repris, que peut-on dire de la façon dont ils l'ont été ?
2. Note $p_n$ la probabilité cherchée pour $n$ messieurs. Conditionne sur le premier monsieur qui part.
3. Si le premier à partir est le numéro $k$, combien de chapeaux lui vont ? Quelle est la probabilité qu'il prenne le sien ?

## Solution

**Un seul scénario convient.** Numérotons messieurs et chapeaux de $1$ à $n$ par taille croissante. Le monsieur $k$ n'emporte qu'un chapeau de numéro $\geq k$. Si tous les chapeaux sont emportés, chacun l'est par un monsieur de numéro au plus égal au sien : le chapeau $n$ revient au monsieur $n$, puis le chapeau $n-1$ à un monsieur de numéro $\leq n-1$ non encore servi, donc au monsieur $n - 1$, etc. Il faut donc que **chacun reparte avec son propre chapeau.** Appelons $p_n$ cette probabilité.

**Relation de récurrence.** Le premier monsieur à partir est le numéro $k$ avec la probabilité $\dfrac{1}{n}$. Pour lui, les chapeaux qui rentrent sont ceux de numéro $k, k+1, \ldots, n$ : ils sont au nombre de $n - k + 1$. Le portier essaie les chapeaux dans un ordre aléatoire ; le premier à rentrer est donc l'un de ces $n - k + 1$ chapeaux, chacun avec la même probabilité. Le monsieur prend le sien avec la probabilité $\dfrac{1}{n-k+1}$. Ensuite, restent $n - 1$ messieurs avec leurs $n - 1$ chapeaux : la situation est la même, et la probabilité de poursuivre sans accroc est $p_{n-1}$. Donc
$$p_n = \frac{1}{n} \sum_{k=1}^{n} \frac{1}{n-k+1} \; p_{n-1} = \frac{1 + \frac{1}{2} + \cdots + \frac{1}{n}}{n} \; p_{n-1} = \frac{H_n}{n}\, p_{n-1},$$
où $H_n = 1 + \dfrac{1}{2} + \cdots + \dfrac{1}{n}$.

Avec $p_1 = 1$ (le seul monsieur prend nécessairement son chapeau) :
$$p_{10} = \frac{H_2}{2} \cdot \frac{H_3}{3} \cdots \frac{H_{10}}{10} = \frac{1}{10!}\left(1 + \tfrac{1}{2}\right)\left(1 + \tfrac{1}{2} + \tfrac{1}{3}\right) \cdots \left(1 + \tfrac{1}{2} + \cdots + \tfrac{1}{10}\right).$$

Un calcul numérique donne $p_{10} \approx \text{0,000516}$. (Pour vérifier la formule, avec $n = 4$ on trouve $p_4 = \dfrac{275}{1152} \approx \text{0,24}$ ; un calcul exhaustif confirme cette valeur.)

**La probabilité est $\dfrac{1}{10!}\displaystyle\prod_{j=2}^{10} H_j \approx \text{0,000516}$.**
