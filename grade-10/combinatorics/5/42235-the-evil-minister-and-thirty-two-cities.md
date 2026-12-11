---
id: "42235"
title: "Le ministre diabolique et les trente-deux villes"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 60
tags: [graphe-oriente, tournoi, recurrence, circuit, optimisation]
adapted_from: null
see_also: ["41451"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 66584 ; олимпиада Название Московская математическая олимпиада год Номер 84 Год 2021 класс Класс 8 задача Номер 6"
  url: "https://problems.ru/view_problem_details_new.php?id=66584"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/66584.html"
---
## Statement

Dans un pays, $32$ villes sont reliées deux à deux par une route à sens unique. Un ministre malfaisant veut organiser la circulation de façon que, **lorsqu'on quitte une ville, on ne puisse plus jamais y revenir**. Pour cela, chaque jour à partir du $1^{\text{er}}$ juin $2021$, il peut changer le sens de la circulation sur **une** route.

Montrer qu'il peut réussir avant l'année $2022$ (c'est-à-dire en au plus $214$ jours).

## Hints

1. Dans quel cas ne peut-on jamais revenir à une ville après l'avoir quittée ? Pense à un ordre sur les villes où toutes les routes vont dans le même sens.
2. Cherche une formule pour $2^n$ villes plutôt que pour $32$, et fais une récurrence : partage les villes en deux groupes de $2^{n-1}$.
3. Mets dans le premier groupe les villes d'où partent le plus de routes. Combien de routes partent du premier groupe, au minimum ?
4. Oriente d'abord toutes les routes entre les groupes du premier vers le second, puis traite chaque groupe séparément.

## Solution

On démontre une formule plus générale : avec $2^n$ villes, le ministre y arrive en au plus
$$f(n) = 2^{n-2}\,(2^n - n - 1)$$
jours. Pour $n = 5$ (soit $32$ villes), on obtient $f(5) = 8 \times (32 - 6) = 208$, qui est inférieur à $214$. (Du $1^{\text{er}}$ juin au $31$ décembre, il y a bien $30 + 31 + 31 + 30 + 31 + 30 + 31 = 214$ jours.)

**Un lemme.** Soit un pays de $2k$ villes reliées deux à deux par des routes à sens unique. Si l'on choisit les $k$ villes d'où partent le plus de routes, alors le nombre total de routes qui partent de ces $k$ villes est au moins $k^2$.

*Preuve.* Supposons qu'il y en ait moins de $k^2$. Alors, parmi ces $k$ villes, l'une d'elles a au plus $k - 1$ routes sortantes. Mais ces villes ont été choisies avec le plus de routes sortantes : chacune des $k$ autres villes en a donc aussi au plus $k - 1$. Le nombre total de routes serait alors inférieur à $k^2 + k(k-1) = 2k^2 - k$. Or il y a exactement $\binom{2k}{2} = k(2k-1) = 2k^2 - k$ routes. C'est une contradiction.

**Récurrence.** Pour $n = 1$ (deux villes), il y a une seule route : on ne change rien, $f(1) = 0$.

Supposons la formule vraie pour $2^n$ villes, et prenons $2^{n+1}$ villes. On forme deux groupes de $2^n$ villes : le premier contient les villes d'où partent le plus de routes. D'après le lemme (avec $k = 2^n$), au moins $2^{2n}$ routes partent des villes du premier groupe. Parmi elles, il y a au plus $\binom{2^n}{2} = 2^{n-1}(2^n - 1)$ routes à l'intérieur du premier groupe ; donc au moins $2^{2n} - 2^{n-1}(2^n - 1) = 2^{n-1}(2^n + 1)$ vont du premier groupe vers le second.

Il y a en tout $2^n \times 2^n = 2^{2n}$ routes entre les deux groupes. Le nombre de celles qui vont du second groupe vers le premier est donc au plus $2^{2n} - 2^{n-1}(2^n + 1) = 2^{n-1}(2^n - 1)$.

Le ministre retourne d'abord toutes ces routes : au plus $2^{n-1}(2^n - 1)$ jours. Désormais toutes les routes entre les groupes vont du premier vers le second : un trajet qui quitte le second groupe n'y entre plus jamais, et il ne peut revenir au premier. Il reste à traiter chaque groupe séparément (une route ne relie que des villes d'un même groupe) : au plus $f(n)$ jours pour chacun, soit $2 f(n)$ en tout. Au total, au plus
$$2^{n-1}(2^n - 1) + 2 \cdot 2^{n-2}(2^n - n - 1) = 2^{n-1}\bigl(2^{n+1} - n - 2\bigr) = f(n+1)$$
jours, ce qui est bien la formule pour $n + 1$.

**Conclusion.** Pour $32 = 2^5$ villes, $208$ jours suffisent, et $208 \le 214$.
