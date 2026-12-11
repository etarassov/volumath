---
id: "41539"
title: "Une mouche sur les lignes d'un quadrillage"
grade: 11
theme: probability-statistics
difficulty: 3
duration_min: 25
tags: [probabilite, chemins, quadrillage, coefficients-binomiaux, denombrement, reformulation]
adapted_from: null
see_also: ["0155"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65317, questions a) et б) ; Заочная олимпиада по теории вероятностей и статистике, 2011, задача 9. La question в) du site (cercle) dépend d'une figure et n'est pas reprise"
  url: "https://problems.ru/view_problem_details_new.php?id=65317"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65317.html"
---

## Statement

Une mouche part de l'origine $(0, 0)$ d'un quadrillage et se déplace uniquement le long des lignes du quadrillage, vers la droite ou vers le haut. À chaque nœud du quadrillage, elle choisit au hasard la direction suivante : vers la droite ou vers le haut, chacune avec la probabilité $\frac{1}{2}$, indépendamment des choix précédents.

Calculer la probabilité qu'à un moment la mouche passe :

a) par le point $(8, 10)$ ;

b) par le point $(8, 10)$, après avoir parcouru le segment qui joint les points $(5, 6)$ et $(6, 6)$.

## Hints

1. Combien de pas faut-il pour atteindre $(8, 10)$ ? Si on ne regarde que ces pas, combien de chemins différents la mouche peut-elle suivre, et ces chemins sont-ils équiprobables ?
2. Un chemin qui va de $(0, 0)$ à $(8, 10)$ est une suite de $18$ pas, dont $8$ vers la droite. Combien y en a-t-il ?
3. b) Découper le chemin en trois morceaux : de $(0, 0)$ à $(5, 6)$, le pas de $(5, 6)$ à $(6, 6)$, de $(6, 6)$ à $(8, 10)$.

## Solution

**Chemins équiprobables.** Pour atteindre $(8, 10)$, il faut exactement $8 + 10 = 18$ pas. Regardons seulement les $18$ premiers pas de la mouche : il y a $2^{18}$ suites possibles de pas (droite ou haut), qui sont équiprobables, de probabilité $\frac{1}{2^{18}}$ chacune.

**a)** La mouche passe par $(8, 10)$ si et seulement si, dans ses $18$ premiers pas, elle fait exactement $8$ pas vers la droite (et $10$ vers le haut). Le nombre de ces suites est le nombre de façons de choisir les $8$ positions des pas vers la droite parmi $18$ : $\binom{18}{8} = 43\,758$. La probabilité est
$$\frac{\binom{18}{8}}{2^{18}} = \frac{43\,758}{262\,144} \approx \text{0,167}.$$

**b)** Les chemins qui conviennent se décomposent en trois morceaux :

- de $(0, 0)$ à $(5, 6)$ : $11$ pas dont $5$ vers la droite, soit $\binom{11}{5} = 462$ chemins ;
- le pas de $(5, 6)$ à $(6, 6)$ : $1$ chemin ;
- de $(6, 6)$ à $(8, 10)$ : $6$ pas dont $2$ vers la droite, soit $\binom{6}{2} = 15$ chemins.

Le nombre de chemins qui conviennent est $462 \times 1 \times 15 = 6930$, et la probabilité est
$$\frac{6930}{2^{18}} = \frac{6930}{262\,144} \approx \text{0,026}.$$
