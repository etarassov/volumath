---
id: "41612"
title: "Le code oublié de la consigne"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [denombrement, principe-multiplicatif, inclusion-exclusion, disjonction-de-cas, chiffres]
adapted_from: null
see_also: ["0387"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60345 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 1, задача 02.011"
  url: "https://problems.ru/view_problem_details_new.php?id=60345"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60345.html"
---

## Statement

Un voyageur a laissé son sac dans une consigne automatique. Pour l'ouvrir, il faut composer
un code de cinq chiffres (de $00000$ à $99999$), mais il l'a oublié. Il se souvient seulement
que le code contenait les blocs $23$ et $37$, c'est-à-dire un $2$ suivi immédiatement d'un $3$,
et quelque part un $3$ suivi immédiatement d'un $7$.

Combien de codes doit-il essayer, au minimum, pour être sûr d'ouvrir la consigne ?

## Hints

1. Les deux blocs peuvent partager leur $3$ : le code contient alors le bloc $237$. Ou bien ils
   sont séparés.
2. Si les blocs sont séparés, l'un est à gauche de l'autre, et il reste un seul chiffre libre.
3. Certains codes peuvent avoir été comptés dans deux cas à la fois. Cherche-les : ils
   contiennent le bloc $237$ **et** un deuxième $23$ ou un deuxième $37$.

## Solution

Il s'agit de compter les codes qui contiennent à la fois $23$ et $37$.

**Cas 1 : le code contient le bloc $237$.** Ce bloc peut occuper les places $1$-$2$-$3$,
$2$-$3$-$4$ ou $3$-$4$-$5$, et les deux chiffres restants sont libres : $3 \times 10^2 = 300$
codes.

**Cas 2 : les deux blocs sont séparés, $23$ à gauche de $37$.** Il reste un chiffre libre,
qui peut être avant, entre ou après les deux blocs : ${\ast}2337$, $23{\ast}37$, $2337{\ast}$.
Cela fait $3 \times 10 = 30$ codes.

**Cas 3 : les deux blocs sont séparés, $37$ à gauche de $23$.** De même, $30$ codes :
${\ast}3723$, $37{\ast}23$, $3723{\ast}$.

**Les codes comptés deux fois.** Les cas 2 et 3 n'ont aucun code en commun : un code de cinq
chiffres ne peut pas contenir à la fois $2337$ et $3723$. Mais un code du cas 2 ou du cas 3 peut
contenir aussi le bloc $237$, et il a alors été compté une deuxième fois dans le cas 1. Pour
cela, le chiffre libre doit former un bloc $237$ avec ses voisins.

- Cas 2 : dans $23{\ast}37$, le choix ${\ast} = 2$ donne $23237$ et le choix ${\ast} = 7$ donne
  $23737$. Les formes ${\ast}2337$ et $2337{\ast}$ ne contiennent jamais $237$.
- Cas 3 : ${\ast}3723$ avec ${\ast} = 2$ donne $23723$, et $3723{\ast}$ avec ${\ast} = 7$ donne
  $37237$. La forme $37{\ast}23$ ne contient jamais $237$.

Ce sont **quatre** codes, $23237$, $23737$, $23723$ et $37237$, chacun compté une fois de trop.

Le nombre de codes est donc

$$300 + 30 + 30 - 4 = 356 .$$

**Il doit essayer $356$ codes.**
