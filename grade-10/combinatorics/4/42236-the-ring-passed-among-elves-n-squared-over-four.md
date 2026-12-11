---
id: "42236"
title: "L'Anneau de pouvoir passe d'elfe en elfe"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 45
tags: [graphe-oriente, plus-court-chemin, optimisation, maximum, partie-entiere]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67609 ; олимпиада Название Московская математическая олимпиада год Год 2026 Номер 89 класс Класс 8 задача Номер 6"
  url: "https://problems.ru/view_problem_details_new.php?id=67609"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/67609.html"
---
## Statement

Un conseil compte $n \ge 5$ elfes. Chacun fait confiance à un ou plusieurs autres elfes (la confiance n'est pas forcément réciproque). Ils veulent qu'un elfe prenne l'Anneau, puis que le porteur de l'Anneau le transmette toujours à un elfe en qui il a confiance. On sait que, de cette façon, l'Anneau peut aller (éventuellement par plusieurs transmissions) de n'importe quel elfe à n'importe quel autre.

Les elfes veulent agir de sorte que, après $k$ transmissions, l'Anneau soit passé au moins une fois entre les mains de chaque elfe. Quel est le plus petit $k$ (pour $n$ donné) pour lequel ils y arrivent **à coup sûr**, quelle que soit la manière dont les confiances sont distribuées ?

## Hints

1. Appelle « distance » de $x$ à $y$ le plus petit nombre de transmissions pour aller de $x$ à $y$. Prends deux elfes à distance maximale $m$ et majore le nombre de transmissions en fonction de $m$.
2. Combien vaut au plus $m(n-m)$ quand $m$ est un entier ?
3. Pour la borne dans l'autre sens, construis un réseau de confiances où il faut beaucoup de transmissions : deux elfes $K$ et $G$, des elfes « ordinaires » qui ne font confiance qu'à $G$, et une chaîne de $r$ elfes entre $G$ et $K$.

## Solution

**Un nombre de transmissions qui suffit.** Pour deux elfes $x$ et $y$, notons $d(x, y)$ le plus petit nombre de transmissions pour aller de $x$ à $y$. Soit $m$ la plus grande de ces distances, atteinte pour deux elfes $x$ et $y$.

Les elfes suivent un trajet le plus court de $x$ à $y$ : en $m$ transmissions, l'Anneau passe par $m + 1$ elfes. Il reste $n - (m+1)$ elfes à visiter. Pour chacun, on transmet l'Anneau, à partir du porteur actuel, par un plus court trajet : au plus $m$ transmissions chacun (toutes les distances sont $\le m$). Au total, au plus
$$m + m\,(n - m - 1) = m\,(n - m)$$
transmissions. Or, pour tout nombre réel $m$, $m(n-m) \le \dfrac{n^2}{4}$, et comme $m(n-m)$ est entier, il est au plus $\left\lfloor \dfrac{n^2}{4} \right\rfloor$. Donc $k = \lfloor n^2/4 \rfloor$ transmissions suffisent toujours.

**Un cas où il en faut autant.** Posons $s = \left\lfloor \dfrac{n+1}{2} \right\rfloor$ (donc $s \ge 3$) et $r = s - 3 \ge 0$. Choisissons deux elfes $K$ et $G$, $r$ elfes « intermédiaires » $I_1, \ldots, I_r$, et les $n - r - 2$ autres elfes, dits « ordinaires ». Les confiances sont les suivantes :

- $K$ ne fait confiance qu'aux elfes ordinaires (à tous) ;
- chaque elfe ordinaire ne fait confiance qu'à $G$ ;
- $G$ fait confiance à $I_1$, $I_1$ à $I_2$, …, $I_r$ à $K$ (si $r = 0$, $G$ fait confiance à $K$).

L'Anneau peut aller de n'importe quel elfe à n'importe quel autre. Mais pour passer d'un elfe ordinaire à un autre, il doit aller à $G$ (une transmission), suivre la chaîne jusqu'à $K$ ($r + 1$ transmissions), puis aller à l'autre elfe ordinaire (une transmission) : au moins $r + 3 = s$ transmissions. Il y a $n - r - 2 = n - s + 1$ elfes ordinaires à visiter : une fois arrivé chez le premier, chacun des $n - s$ autres demande au moins $s$ transmissions. Il faut donc au moins $s\,(n - s)$ transmissions. Or
$$s(n-s) = \left\lfloor \frac{n^2}{4} \right\rfloor$$
(si $n$ est pair, $s = n/2$ et on trouve $n^2/4$ ; si $n$ est impair, $s = (n+1)/2$ et on trouve $(n^2-1)/4$).

**Conclusion.** Le plus petit $k$ qui marche à coup sûr est $k = \left\lfloor \dfrac{n^2}{4} \right\rfloor$.
