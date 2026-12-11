---
id: "41505"
title: "Combien de pavés dans un pavé découpé ?"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, principe-multiplicatif, paires, quadrillage, espace]
adapted_from: null
see_also: ["3617"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65185 ; Московская математическая регата, 2014/15, 10 класс, задача 10.5.3"
  url: "https://problems.ru/view_problem_details_new.php?id=65185"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65185.html"
---

## Statement

Un pavé droit de dimensions $m \times n \times k$ (des entiers) est découpé en cubes de côté $1$ par des plans parallèles à ses faces.

Combien de pavés droits peut-on voir dans ce découpage, en comptant le pavé de départ ? On compte tous les pavés dont les faces sont portées par les plans de découpe ou par les faces du grand pavé, quelle que soit leur taille.

## Hints

1. Commence par la question en dimension $2$ : combien de rectangles dans un quadrillage de $m \times n$ carreaux ?
2. Dans la direction de longueur $m$, combien y a-t-il de plans de découpe, en comptant les deux faces du bout ?
3. Un pavé est déterminé par le choix de deux de ces plans dans chacune des trois directions.

## Solution

**Les plans de découpe.** Dans la direction de longueur $m$, le pavé est coupé par des plans espacés de $1$. En comptant les deux faces extrêmes, il y a $m + 1$ plans perpendiculaires à cette direction. De même, il y a $n + 1$ plans dans la deuxième direction et $k + 1$ dans la troisième.

**Un pavé, c'est trois paires de plans.** Un petit pavé du découpage a deux faces perpendiculaires à la première direction : elles sont portées par deux plans différents parmi les $m + 1$. De même pour les deux autres directions. Inversement, deux plans choisis dans chaque direction délimitent exactement un pavé.

**Compter les paires.** Le nombre de façons de choisir deux plans parmi $m + 1$ est

$$\frac{(m+1)m}{2},$$

car on a $m + 1$ choix pour le premier, $m$ pour le second, et chaque paire est comptée deux fois. De même, il y a $\frac{(n+1)n}{2}$ et $\frac{(k+1)k}{2}$ paires dans les deux autres directions.

**Multiplier.** Les trois choix sont indépendants, donc le nombre de pavés est

$$\frac{(m+1)m}{2} \times \frac{(n+1)n}{2} \times \frac{(k+1)k}{2} = \frac{m n k (m+1)(n+1)(k+1)}{8}.$$

**Réponse.** On voit $\frac{1}{8}\, m n k (m+1)(n+1)(k+1)$ pavés. Par exemple, un cube $2 \times 2 \times 2$ en contient $3 \times 3 \times 3 = 27$.

## Going further

Une autre façon de compter, plus surprenante : il y a $(m+1)(n+1)(k+1)$ sommets dans le découpage. Deux sommets qui ne sont dans aucun plan commun parallèle à une face sont les extrémités d'une grande diagonale d'un seul pavé. Pour un sommet donné, il y a $mnk$ autres sommets de ce type. On obtient $\frac{1}{2}(m+1)(n+1)(k+1)\,mnk$ grandes diagonales, et comme chaque pavé en a $4$, on retrouve le même nombre de pavés.
