---
id: "42213"
title: "Cent une villes, des routes à sens unique et au plus deux ou trois routes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, graphe-oriente, principe-des-tiroirs, denombrement, demonstration]
adapted_from: null
see_also: ["42214"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30830 ; книга Автор Генкин С.А., Итенберг И.В., Фомин Д.В. Год издания 1994 Название Ленинградские математические кружки глава Номер 13 Название Графы-2 задача Номер 052 ; hypothèse « au plus une route entre deux villes » ajoutée à l'énoncé, nécessaire à la preuve"
  url: "https://problems.ru/view_problem_details_new.php?id=30830"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30830.html"
---
## Statement

Un pays compte $101$ villes. Deux villes sont reliées par au plus une route, et toutes les routes sont à sens unique.

a) Chaque ville est reliée à chacune des $100$ autres, et dans chaque ville arrivent $50$ routes et partent $50$ routes. Montrer que, de n'importe quelle ville, on peut aller à n'importe quelle autre en passant par au plus **deux** routes.

b) Cette fois, certaines villes seulement sont reliées entre elles, mais dans chaque ville arrivent $40$ routes et partent $40$ routes. Montrer que, de n'importe quelle ville, on peut aller à n'importe quelle autre en passant par au plus **trois** routes.

## Hints

1. a) Choisis deux villes $A$ et $B$. Si la route entre elles va de $A$ vers $B$, c'est fini. Sinon, elle va de $B$ vers $A$. Regarde les villes où l'on arrive depuis $A$, et les villes d'où l'on peut aller vers $B$.
2. a) Ces deux groupes ont $50$ villes chacun, et ils sont pris parmi les $99$ villes autres que $A$ et $B$. Que peux-tu dire de leur intersection ?
3. b) Raisonne par l'absurde : suppose qu'on ne puisse pas aller de $A$ à $B$ en trois routes ou moins. Forme trois groupes de villes : celles où l'on arrive depuis $A$, celles qui mènent à $B$ (avec $B$ lui-même) et le reste.
4. b) Compte les routes qui partent du premier groupe, et regarde où elles peuvent aller.

## Solution

**a)** Soient $A$ et $B$ deux villes. Si la route qui les relie va de $A$ vers $B$, on y va en une route. Sinon, elle va de $B$ vers $A$.

Considérons :

- l'ensemble $X$ des $50$ villes où mène une route partant de $A$ ;
- l'ensemble $Y$ des $50$ villes d'où part une route arrivant en $B$.

Aucune route ne va de $A$ vers $B$, donc $B \notin X$ et $A \notin Y$ ; de plus $A \notin X$ et $B \notin Y$. Ainsi $X$ et $Y$ sont deux ensembles de $50$ villes chacun, pris parmi les $99$ villes autres que $A$ et $B$. Comme $50 + 50 = 100 > 99$, ils ont une ville commune $C$. Alors $A \to C \to B$ : on va de $A$ à $B$ en deux routes.

**b)** Soient $A$ et $B$ deux villes. Supposons, par l'absurde, qu'on ne puisse pas aller de $A$ à $B$ en au plus trois routes. En particulier il n'y a ni route directe de $A$ vers $B$, ni chemin de deux routes.

Formons trois groupes de villes :

- $G_1$ : les $40$ villes où mène une route partant de $A$ ;
- $G_2$ : $B$ et les $40$ villes d'où part une route arrivant en $B$ (soit $41$ villes) ;
- $G_3$ : toutes les autres villes, hors $A$.

Les groupes $G_1$ et $G_2$ n'ont aucune ville commune : une ville $x$ de $G_1$ et de $G_2$ donnerait $A \to x \to B$ (ou $A \to B$ si $x = B$). De plus $A$ n'est dans aucun d'eux. Il y a donc $101 - 1 - 40 - 41 = 19$ villes dans $G_3$.

*Les routes qui partent de $G_1$.* Il y en a $40 \times 40 = 1600$. Où peuvent-elles aller ?

- Vers $A$ : aucune, puisque $A$ envoie déjà une route vers chacune des villes de $G_1$ et que deux villes sont reliées par au plus une route.
- Vers une ville de $G_1$ : chaque paire de villes de $G_1$ porte au plus une route, donc au plus $\dfrac{40 \times 39}{2} = 780$ routes.
- Vers une ville de $G_3$ : au plus $40 \times 19 = 760$ routes.

Ces trois possibilités font au plus $780 + 760 = 1540$ routes, qui est inférieur à $1600$. Il y a donc au moins une route qui va d'une ville $x$ de $G_1$ vers une ville $y$ de $G_2$. On a alors $A \to x \to y \to B$ (ou $A \to x \to B$ si $y = B$) : on va de $A$ à $B$ en au plus trois routes. C'est la contradiction cherchée.

**Conclusion.** De toute ville on peut aller à toute autre en au plus trois routes.
