---
id: "41225"
title: "Faire tomber des briques d'un escalier"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [partition, diagramme-de-young, ordre, monovariant, demonstration]
adapted_from: null
see_also: ["41226", "41227"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61420 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 10, § 4, задача 10.69"
  url: "https://problems.ru/view_problem_details_new.php?id=61420"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61420.html"
---

## Statement

Un **escalier** de $s$ briques à trois rangées au plus est un triplet d'entiers
$\alpha = (\alpha_1, \alpha_2, \alpha_3)$ avec $\alpha_1 \geq \alpha_2 \geq \alpha_3 \geq 0$ et
$\alpha_1 + \alpha_2 + \alpha_3 = s$ : la rangée du haut a $\alpha_1$ briques, celle du milieu
$\alpha_2$, celle du bas $\alpha_3$, toutes alignées à gauche.

Soient $\alpha$ et $\beta$ deux escaliers ayant le même nombre $s$ de briques. On dit que
$\alpha$ **domine** $\beta$ si

$$\alpha_1 \geq \beta_1 \qquad \text{et} \qquad \alpha_1 + \alpha_2 \geq \beta_1 + \beta_2 .$$

Faire **tomber une brique**, c'est prendre la dernière brique d'une rangée et la poser au bout
d'une rangée plus basse, à condition que le résultat soit encore un escalier. Autrement dit,
c'est remplacer $(\alpha_1, \alpha_2, \alpha_3)$ par l'un des triplets

$$(\alpha_1 - 1, \alpha_2 + 1, \alpha_3), \qquad (\alpha_1 - 1, \alpha_2, \alpha_3 + 1), \qquad (\alpha_1, \alpha_2 - 1, \alpha_3 + 1),$$

pourvu que ses termes soient encore rangés dans l'ordre décroissant.

Montrer que $\alpha$ domine $\beta$ si et seulement si l'on peut passer de $\alpha$ à $\beta$ en
faisant tomber des briques une par une (éventuellement aucune).

## Hints

1. Le sens facile : vérifie qu'une chute de brique ne peut pas augmenter $\alpha_1$, ni $\alpha_1 + \alpha_2$. Que peut-on en déduire ?
2. Pour l'autre sens, mesure l'écart entre $\alpha$ et $\beta$ par $D = (\alpha_1 - \beta_1) + (\alpha_1 + \alpha_2 - \beta_1 - \beta_2)$, un entier positif ou nul. Que se passe-t-il si $D = 0$ ?
3. Si $\alpha \neq \beta$, il faut trouver une chute de brique qui donne un escalier dominant encore $\beta$ et qui fait baisser $D$. Distingue trois cas : $\alpha_1 = \beta_1$ ; $\alpha_1 + \alpha_2 = \beta_1 + \beta_2$ ; les deux inégalités strictes.
4. Dans chaque cas, vérifie soigneusement que le résultat est encore un escalier (termes décroissants) : c'est là qu'il faut utiliser les inégalités sur $\beta$.

## Solution

**Si l'on peut passer de $\alpha$ à $\beta$, alors $\alpha$ domine $\beta$.** Lors d'une chute
de brique, $\alpha_1$ diminue de $1$ ou reste le même, et $\alpha_1 + \alpha_2$ diminue de $1$
ou reste le même (une brique ne monte jamais). Donc au fil des chutes, la rangée du haut et le
total des deux rangées du haut ne peuvent que diminuer : à la fin, $\beta_1 \leq \alpha_1$ et
$\beta_1 + \beta_2 \leq \alpha_1 + \alpha_2$, c'est-à-dire que $\alpha$ domine $\beta$.

**Si $\alpha$ domine $\beta$, on peut passer de $\alpha$ à $\beta$.** Posons

$$D = (\alpha_1 - \beta_1) + (\alpha_1 + \alpha_2 - \beta_1 - \beta_2) .$$

C'est un entier positif ou nul. Si $D = 0$, les deux parenthèses sont nulles : $\alpha_1 = \beta_1$,
$\alpha_2 = \beta_2$, et comme les totaux sont égaux $\alpha_3 = \beta_3$. Donc $\alpha = \beta$.

Supposons $D > 0$. Montrons qu'on peut faire tomber une brique de $\alpha$ pour obtenir un escalier
$\alpha'$ qui domine encore $\beta$, avec un $D$ plus petit. En répétant, $D$ diminue à chaque fois,
donc atteint $0$ après un nombre fini de chutes, et l'on est alors arrivé à $\beta$.

Rappelons que $\beta_1 \geq \beta_2 \geq \beta_3$, et que $3\beta_1 \geq s$ puisque $\beta_1$ est
le plus grand des trois termes.

*Cas 1 : $\alpha_1 = \beta_1$.* Alors $\alpha_1 + \alpha_2 > \beta_1 + \beta_2$ (sinon $D = 0$), donc
$\alpha_2 > \beta_2$, et comme les totaux sont égaux, $\alpha_3 < \beta_3$. On fait tomber une
brique de la deuxième rangée vers la troisième : $\alpha' = (\alpha_1, \alpha_2 - 1, \alpha_3 + 1)$.
C'est un escalier, car $\alpha_2 \geq \beta_2 + 1 \geq \beta_3 + 1 \geq \alpha_3 + 2$. Il domine
$\beta$ : la première rangée n'a pas changé, et $\alpha_1 + \alpha_2 - 1 \geq \beta_1 + \beta_2$
puisque l'inégalité était stricte.

*Cas 2 : $\alpha_1 + \alpha_2 = \beta_1 + \beta_2$.* Alors $\alpha_1 > \beta_1$, donc
$\alpha_2 < \beta_2$, et $\alpha_3 = \beta_3$. On fait tomber une brique de la première rangée vers
la deuxième : $\alpha' = (\alpha_1 - 1, \alpha_2 + 1, \alpha_3)$. C'est un escalier, car
$\alpha_1 \geq \beta_1 + 1 \geq \beta_2 + 1 \geq \alpha_2 + 2$. Il domine $\beta$, car
$\alpha_1 - 1 \geq \beta_1$ et la somme des deux premières rangées n'a pas changé.

*Cas 3 : $\alpha_1 > \beta_1$ et $\alpha_1 + \alpha_2 > \beta_1 + \beta_2$.* Ici, n'importe quelle
chute donne un $\alpha'$ qui domine encore $\beta$, puisque chaque quantité baisse d'au plus $1$ et
que les deux inégalités sont strictes. Il suffit qu'une chute au moins soit possible.

- Si $\alpha_1 > \alpha_2 > \alpha_3$, on prend $\alpha' = (\alpha_1 - 1, \alpha_2, \alpha_3 + 1)$, qui est bien un escalier.
- Si $\alpha_1 = \alpha_2$, on prend $\alpha' = (\alpha_1, \alpha_2 - 1, \alpha_3 + 1)$. C'est un escalier dès que $\alpha_2 \geq \alpha_3 + 2$. Or si l'on avait $\alpha_3 \geq \alpha_2 - 1$, on aurait $s = 2\alpha_1 + \alpha_3 \geq 3\alpha_1 - 1$, donc $3\beta_1 \geq s \geq 3\alpha_1 - 1$, donc $\beta_1 \geq \alpha_1 - \frac{1}{3}$, c'est-à-dire $\beta_1 \geq \alpha_1$ puisque ce sont des entiers. C'est contraire à $\alpha_1 > \beta_1$.
- Si $\alpha_1 > \alpha_2 = \alpha_3$, on prend $\alpha' = (\alpha_1 - 1, \alpha_2 + 1, \alpha_3)$. C'est un escalier dès que $\alpha_1 \geq \alpha_2 + 2$. Or si $\alpha_1 = \alpha_2 + 1$, alors $s = 3\alpha_1 - 2$, et $3\beta_1 \geq s$ donne $\beta_1 \geq \alpha_1 - \frac{2}{3}$, donc $\beta_1 \geq \alpha_1$, ce qui est encore contraire à l'hypothèse.

Dans tous les cas, $\alpha'$ domine $\beta$, et $D$ a diminué de $1$ ou de $2$.

**Conclusion : $\alpha$ domine $\beta$ si et seulement si $\beta$ s'obtient à partir de $\alpha$
par des chutes de briques.**
