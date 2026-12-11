---
id: "41657"
title: "Une grenouille sur un hexagone, et la mine au sommet opposé"
grade: 11
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [denombrement, recurrence, chemins, graphe, probabilites, suites]
adapted_from: null
see_also: ["41647"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61474, пункты а), б), в) ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 11, § 2, задача 11.047. Le point г) (durée de vie moyenne) n'est pas repris. Formules vérifiées par ordinateur"
  url: "https://problems.ru/view_problem_details_new.php?id=61474"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61474.html"
---

## Statement

Une grenouille saute sur les sommets d'un hexagone $ABCDEF$ : à chaque saut, elle va dans l'un des deux sommets voisins du sien (avec la même probabilité pour chacun, dans la question c).

a) De combien de façons peut-elle aller de $A$ à $C$ en exactement $n$ sauts ?

b) Même question si elle n'a pas le droit de sauter sur $D$.

c) *La grenouille sapeur.* Il y a une mine en $D$. La grenouille part de $A$ et saute à chaque seconde. Quelle est la probabilité qu'elle soit encore en vie après $n$ secondes ? (On traitera le cas où $n$ est pair.)

## Hints

1. Comment sont les sommets d'arrivée possibles après un nombre pair de sauts ?
2. Regardez la grenouille toutes les deux secondes : elle est alors sur $A$, $C$ ou $E$. Combien de façons de passer de l'un à l'autre en deux sauts ?
3. a) Notez $x_m$ le nombre de façons d'être en $A$ après $2m$ sauts, et $y_m$ celui d'être en $C$ (autant qu'en $E$). Trouvez $x_{m+1}$ et $y_{m+1}$.
4. b) Quels déplacements en deux sauts passent par $D$ ?

## Solution

**Parité.** Chaque saut change la parité de la position (si on numérote les sommets $A = 0$, $B = 1, \ldots, F = 5$). Pour aller de $A$ à $C$, il faut donc un nombre **pair** de sauts, $n = 2m$ ; si $n$ est impair, il y a $0$ façon.

**a)** Regardons la grenouille après $0, 2, 4, \ldots$ sauts : elle est sur $A$, $C$ ou $E$. En deux sauts, depuis $A$ :

- retour en $A$ : $2$ façons (via $B$ ou via $F$) ;
- aller en $C$ : $1$ façon (via $B$) ; aller en $E$ : $1$ façon (via $F$).

Il en va de même pour $C$ et $E$ : $2$ façons de rester, $1$ façon d'aller sur chacun des deux autres. Notons $x_m$ et $y_m$ le nombre de façons d'être en $A$, respectivement en $C$, après $2m$ sauts ($E$ a le même nombre que $C$ par symétrie). Alors
$$x_{m+1} = 2x_m + y_m + y_m, \qquad y_{m+1} = x_m + 2y_m + y_m .$$
Posons $e_m = x_m - y_m$ : alors $e_{m+1} = (2x_m + 2y_m) - (x_m + 3y_m) = x_m - y_m = e_m$, et $e_0 = 1 - 0 = 1$, donc $x_m - y_m = 1$ pour tout $m$. Par ailleurs le nombre total de chemins de $2m$ sauts est $2^{2m} = 4^m$, d'où $x_m + 2y_m = 4^m$. En soustrayant, $3y_m = 4^m - 1$ :

**le nombre de chemins de $A$ à $C$ en $n = 2m$ sauts est $\dfrac{2^n - 1}{3}$.** (Pour $n = 2, 4, 6$ : $1, 5, 21$.)

**b)** Si on évite $D$, les trajets de deux sauts entre $C$ et $E$ (qui passent par $D$) sont interdits. Les trajets de deux sauts qui restent permis sont :

- de $A$ vers $A$ : $2$ ; de $A$ vers $C$ : $1$ ; de $A$ vers $E$ : $1$ ;
- de $C$ vers $C$ : $1$ (via $B$, l'autre passerait par $D$) ; de $C$ vers $A$ : $1$ ; de $C$ vers $E$ : $0$ ; et de même pour $E$.

Avec les mêmes notations, $y_{m+1} = x_m + y_m$ et $x_{m+1} = 2x_m + 2y_m$, donc $x_{m+1} = 2y_{m+1}$ pour tout $m \geq 0$. Comme $x_1 = 2$, $y_1 = 1$, on a $x_m = 2y_m$ pour $m \geq 1$, d'où $y_{m+1} = x_m + y_m = 3y_m$. Avec $y_1 = 1$ :

**le nombre de chemins sans passer par $D$ est $y_m = 3^{m-1} = 3^{\,n/2 - 1}$** pour $n = 2m \geq 2$ pair. (Pour $n = 2, 4, 6$ : $1, 3, 9$.)

**c)** La grenouille est en vie à l'instant $n = 2m$ si et seulement si son chemin n'a pas touché $D$. Un chemin de $2m$ sauts qui ne passe jamais par $D$ part de $A$ et finit en $A$, $C$ ou $E$ (aux instants pairs, elle ne peut jamais être en $D$ : $D$ est à distance impaire de $A$). Il y en a, d'après b), $x_m + 2y_m = 2y_m + 2y_m = 4 \times 3^{m-1}$. Les $2^{2m} = 4^m$ chemins possibles sont équiprobables (chaque saut a deux choix équiprobables), donc
$$\text{probabilité de survie} = \frac{4 \times 3^{m-1}}{4^m} = \left(\frac{3}{4}\right)^{m-1}.$$

**La grenouille est encore en vie à l'instant $n = 2m$ avec la probabilité $\left(\frac{3}{4}\right)^{m-1}$** (et la même probabilité à l'instant $2m - 1$).
