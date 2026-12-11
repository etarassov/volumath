---
id: "41503"
title: "Deux pièces d'échecs qui ne s'attaquent pas"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [denombrement, echiquier, disjonction-de-cas, paires, principe-multiplicatif]
adapted_from: null
see_also: ["41536"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30348 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 3 «Комбинаторика-1», задача 039"
  url: "https://problems.ru/view_problem_details_new.php?id=30348"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30348.html"
---

## Statement

De combien de façons peut-on placer sur un échiquier ($8 \times 8$ cases) deux pièces de même couleur et de même nature, de sorte qu'elles ne s'attaquent pas l'une l'autre, dans chacun des cas suivants ?

a) deux tours ;

b) deux rois ;

c) deux fous ;

d) deux cavaliers ;

e) deux dames.

Les pièces sont identiques : échanger leurs places ne donne pas une nouvelle position.

## Hints

1. Place d'abord une pièce, compte les cases où la deuxième peut aller, puis n'oublie pas que chaque position est comptée deux fois.
2. Pour les tours : une tour attaque toute sa ligne et toute sa colonne.
3. Pour les autres pièces, le nombre de cases attaquées dépend de la case de départ : sépare les cases en familles (coins, bords, centre...) et compte chaque famille.
4. Un fou sur une case du bord attaque $7$ cases, puis $9$, $11$, $13$ cases en se rapprochant du centre.

## Solution

Dans chaque cas, on place la première pièce sur l'une des $64$ cases, on compte les cases où la seconde peut aller sans être attaquée, et on divise le total par $2$ car on a compté chaque position deux fois (en ordre différent). On note « libres » les cases ni occupées ni attaquées.

**a) Tours.** Une tour sur une case en occupe une, et attaque $7$ cases de sa ligne et $7$ de sa colonne : $64 - 1 - 14 = 49$ cases libres, quelle que soit la case. Total : $64 \times 49 : 2 = \mathbf{1568}$.

**b) Rois.** Un roi attaque les cases voisines : $3$ pour un coin ($4$ coins), $5$ pour une case de bord non coin ($24$ cases), $8$ pour une case intérieure ($36$ cases). Cases libres : $60$, $58$, $55$. Total :
$$\frac{4 \times 60 + 24 \times 58 + 36 \times 55}{2} = \frac{240 + 1392 + 1980}{2} = \mathbf{1806}.$$

**c) Fous.** Un fou attaque les cases de ses deux diagonales. Selon la « couronne » où il se trouve, il attaque $7$ cases (bord : $28$ cases), $9$ (deuxième couronne : $20$ cases), $11$ (troisième : $12$ cases) ou $13$ (centre : $4$ cases). Cases libres : $63 - 7 = 56$, $54$, $52$, $50$. Total :
$$\frac{28 \times 56 + 20 \times 54 + 12 \times 52 + 4 \times 50}{2} = \frac{1568 + 1080 + 624 + 200}{2} = \mathbf{1736}.$$

**d) Cavaliers.** Le nombre de cases attaquées par un cavalier est $2$ (coins : $4$ cases), $3$ ($8$ cases), $4$ ($20$ cases), $6$ ($16$ cases) ou $8$ (les $16$ cases du centre). Cases libres : $61$, $60$, $59$, $57$, $55$. Total :
$$\frac{4 \times 61 + 8 \times 60 + 20 \times 59 + 16 \times 57 + 16 \times 55}{2} = \frac{244 + 480 + 1180 + 912 + 880}{2} = \mathbf{1848}.$$

**e) Dames.** Une dame attaque comme une tour et comme un fou : $14$ cases de sa ligne et de sa colonne, plus $7$, $9$, $11$ ou $13$ cases en diagonale selon la couronne. Cases libres : $63 - 21 = 42$, $40$, $38$, $36$. Total :
$$\frac{28 \times 42 + 20 \times 40 + 12 \times 38 + 4 \times 36}{2} = \frac{1176 + 800 + 456 + 144}{2} = \mathbf{1288}.$$

**Réponses.** $1568$ pour les tours, $1806$ pour les rois, $1736$ pour les fous, $1848$ pour les cavaliers, $1288$ pour les dames.

## Going further

Pour les tours, on peut aussi raisonner ainsi : on choisit deux lignes parmi $8$ et deux colonnes parmi $8$, puis les deux tours occupent une des deux diagonales du rectangle : $\binom{8}{2} \times \binom{8}{2} \times 2 = 28 \times 28 \times 2 = 1568$. Même résultat, deux chemins.
