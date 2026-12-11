---
id: "42215"
title: "Retourner une seule route pour pouvoir aller partout"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, graphe-oriente, recurrence, tournoi, connexite]
adapted_from: null
see_also: ["41451"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30827 ; книга Автор Генкин С.А., Итенберг И.В., Фомин Д.В. Год издания 1994 Название Ленинградские математические кружки глава Номер 13 Название Графы-2 задача Номер 049"
  url: "https://problems.ru/view_problem_details_new.php?id=30827"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30827.html"
---
## Statement

Dans un pays, $100$ villes sont reliées deux à deux par une route à sens unique (chaque couple de villes est relié par exactement une route).

Montrer qu'on peut changer le sens de **au plus une** route, de façon que, de chaque ville, on puisse aller à n'importe quelle autre en suivant les sens.

## Hints

1. Essaie d'abord avec trois villes. Il y a deux sortes de configurations.
2. Pour passer de $n$ villes à $n+1$, enlève une ville bien choisie : une ville où arrive au moins une route et d'où part au moins une route.
3. Montre qu'une telle ville existe dès qu'il y a au moins trois villes : combien de villes peuvent n'avoir aucune route qui y arrive ?
4. Que se passe-t-il quand on remet cette ville dans le réseau ?

## Solution

On démontre la propriété pour $n \ge 3$ villes quelconques, par récurrence sur $n$. Dire que « de chaque ville on peut aller à toutes les autres » revient à dire que le réseau est *fortement connexe*.

**Pour $n = 3$.** Soient trois villes reliées deux à deux. Ou bien les routes forment un « cycle » $A \to B \to C \to A$ et il n'y a rien à changer. Ou bien non, et on a (au nom près) $A \to B$, $B \to C$ et $A \to C$ : on retourne la route $A \to C$ et on obtient le cycle $A \to B \to C \to A$.

**Hérédité.** Supposons la propriété vraie pour $n$ villes, et considérons $n + 1 \ge 4$ villes. 

*Une bonne ville à enlever.* Une ville est « mauvaise » si aucune route n'y arrive, ou si aucune route n'en part. Il y a au plus une ville où aucune route n'arrive : deux telles villes seraient reliées par une route, qui arriverait dans l'une d'elles. De même, il y a au plus une ville d'où aucune route ne part. Il y a donc au plus deux mauvaises villes, et comme $n + 1 \ge 4$, il existe une ville $V$ qui n'est pas mauvaise : une route arrive en $V$ (depuis une ville $X$) et une route part de $V$ (vers une ville $Y$).

*Application de l'hypothèse.* Enlevons $V$. Il reste $n$ villes reliées deux à deux. Par hypothèse de récurrence, on peut retourner au plus une route de façon que, de chaque ville restante, on puisse aller à toute autre ville restante.

*On remet $V$.* Les routes de $V$ n'ont pas été modifiées. Pour toute ville $U$ restante, on va de $U$ à $X$, puis de $X$ à $V$ ; et on va de $V$ à $Y$ puis de $Y$ à toute ville restante. Donc, de chaque ville, on peut aller à chaque autre, y compris vers et depuis $V$.

**Conclusion.** La propriété est vraie pour toutes les valeurs de $n \ge 3$, donc en particulier pour $100$ villes.
