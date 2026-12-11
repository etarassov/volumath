---
id: "41780"
title: "En combien de régions n plans découpent-ils l'espace ?"
grade: 11
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [recurrence, denombrement, regions, coefficients-binomiaux]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 76447 ; Московская математическая олимпиада, 1938 (4-я), 2-й тур, задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=76447"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/76447.html"
---

## Statement

On trace $n$ plans dans l'espace. On suppose qu'ils sont « en position générale » : deux plans ne sont jamais parallèles, trois plans se coupent toujours en un seul point, et quatre plans n'ont jamais de point commun.

En combien de régions ces $n$ plans découpent-ils l'espace ?

## Hints

1. Calculez le nombre de régions pour $n = 0, 1, 2, 3$ (dans la dernière situation, pensez à trois murs qui se rejoignent dans un coin).
2. Ajoutez un $(n+1)$-ième plan. Il est coupé par les $n$ plans précédents suivant $n$ droites. En combien de morceaux ces droites découpent-elles ce plan ?
3. Chaque morceau du nouveau plan coupe en deux une région ancienne. Écrivez une relation entre le nombre de régions avec $n$ plans et avec $n+1$ plans.

## Solution

**Étape 1 : les régions d'un plan coupé par $n$ droites en position générale.** On suppose qu'il n'y a pas deux droites parallèles ni trois droites concourantes. Notons $L_n$ le nombre de régions. On a $L_0 = 1$. Ajoutons une $(n+1)$-ième droite : elle coupe les $n$ autres en $n$ points différents, qui la partagent en $n + 1$ morceaux, et chacun de ces morceaux coupe en deux une région ancienne. Donc $L_{n+1} = L_n + (n + 1)$, d'où
$$L_n = 1 + 1 + 2 + \cdots + n = 1 + \frac{n(n+1)}{2} = \frac{n^2 + n + 2}{2}.$$

**Étape 2 : l'espace.** Notons $K_n$ le nombre de régions de l'espace avec $n$ plans ; $K_0 = 1$. Le $(n+1)$-ième plan est coupé par les $n$ plans précédents suivant $n$ droites. Ces droites sont en position générale dans ce plan (deux d'entre elles ne sont pas parallèles car trois plans se coupent en un point, et trois ne sont pas concourantes car quatre plans n'ont pas de point commun). Elles découpent donc le nouveau plan en $L_n = \frac{n^2+n+2}{2}$ morceaux. Chaque morceau coupe en deux une des régions de l'espace précédentes, donc
$$K_{n+1} = K_n + \frac{n^2 + n + 2}{2}.$$

**Étape 3 : la somme.** En additionnant ces relations de $0$ à $n-1$,
$$K_n = 1 + \sum_{m=0}^{n-1} \frac{m^2 + m + 2}{2} = 1 + n + \sum_{m=0}^{n-1} \binom{m+1}{2}.$$
Or $\sum_{m=0}^{n-1} \binom{m+1}{2} = \binom{2}{2} + \binom{3}{2} + \cdots + \binom{n}{2} = \binom{n+1}{3}$ (formule de la « crosse de hockey » du triangle de Pascal). Ainsi
$$K_n = 1 + n + \frac{(n+1)n(n-1)}{6} = \frac{n^3 + 5n + 6}{6}.$$

Vérification : $K_1 = 2$, $K_2 = 4$, $K_3 = 8$, $K_4 = 15$.

**Réponse : $\dfrac{n^3 + 5n + 6}{6}$ régions, c'est-à-dire $\binom{n}{0} + \binom{n}{1} + \binom{n}{2} + \binom{n}{3}$.**
