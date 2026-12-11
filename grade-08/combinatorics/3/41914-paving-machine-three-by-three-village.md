---
id: "41914"
title: "L'engin qui goudronne toutes les rues du village"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe, degre, parite, minimum, construction]
adapted_from: null
see_also: ["2023", "0234", "41821", "41822", "41823", "41936"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97840 ; Турнир городов, 6-й (1984/1985), осенний тур, 9-10 класс, задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=97840"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/97840.html"
---

## Statement

Un village est construit en forme de carré de $3$ pâtés de maisons sur $3$ pâtés de maisons : chaque pâté est un carré de côté $b$, et il y a $9$ pâtés en tout. Toutes les rues, y compris les quatre côtés du grand carré, doivent être goudronnées.

Une machine à goudronner part du coin $A$ du village et doit y revenir à la fin. Quel est le plus petit trajet qu'elle doit parcourir pour goudronner toutes les rues ?

![Le village : trois pâtés sur trois, la machine part du coin A](41914-figure-1.svg)

## Hints

1. Il y a $24$ tronçons de rue de longueur $b$ à goudronner. La machine doit au moins les parcourir tous : cela donne déjà $24b$. Peut-elle s'en contenter ?
2. Regarde un carrefour d'où partent trois tronçons. La machine y arrive et en repart : combien de tronçons utilise-t-elle à chaque passage ?
3. Combien y a-t-il de carrefours d'où partent un nombre impair de tronçons ?
4. Chaque tronçon répété sert au plus à deux de ces carrefours. Combien de tronçons doit-on repasser au minimum ?

## Solution

**Les tronçons.** Il y a $24$ tronçons de longueur $b$ : par exemple $4 \times 3 = 12$ horizontaux et $12$ verticaux. La machine doit en parcourir au moins $24$.

**Les carrefours impairs.** Aux quatre coins du village, deux tronçons se rejoignent. Aux huit carrefours situés sur le bord, mais pas dans un coin, trois tronçons se rejoignent. Aux quatre carrefours du milieu, quatre tronçons se rejoignent.

La machine revient à son point de départ. Chaque fois qu'elle passe par un carrefour, elle arrive par un tronçon et repart par un autre : elle utilise les tronçons du carrefour **deux par deux**. (Au point de départ $A$, le départ et l'arrivée comptent pour un passage.) Au total, le nombre de fois où elle emprunte un tronçon touchant un carrefour donné est donc **pair**.

Aux huit carrefours où trois tronçons se rejoignent, les trois tronçons ne peuvent pas être parcourus chacun une seule fois : le total serait $3$, impair. L'un au moins de ces trois tronçons est donc parcouru **au moins deux fois**.

**Le minimum.** Il y a $8$ carrefours de ce type, et un tronçon n'a que deux extrémités : un même tronçon répété ne sert qu'à deux carrefours au plus. Il faut donc répéter au moins $8 \div 2 = 4$ tronçons, ce qui ajoute au moins $4b$ au trajet. Le trajet total est donc au moins
$$24b + 4b = 28b.$$

**Un trajet de longueur $28b$.** Parcourons deux fois chacun des quatre tronçons du milieu des côtés (en rouge sur le dessin) : chaque carrefour est alors touché par un nombre pair de tronçons parcourus. Voici un trajet qui part de $A$ et y revient, avec les carrefours repérés par (colonne, ligne), numérotées de $0$ à $3$ à partir de $A$ :
$(0,0)$, $(1,0)$, $(2,0)$, $(2,1)$, $(1,1)$, $(0,1)$, $(0,2)$, $(1,2)$, $(1,1)$, $(1,0)$, $(2,0)$, $(3,0)$, $(3,1)$, $(2,1)$, $(2,2)$, $(1,2)$, $(1,3)$, $(2,3)$, $(2,2)$, $(3,2)$, $(3,1)$, $(3,2)$, $(3,3)$, $(2,3)$, $(1,3)$, $(0,3)$, $(0,2)$, $(0,1)$, $(0,0)$.

Ce trajet compte $28$ tronçons, et il passe sur chaque tronçon de rue.

![Les quatre tronçons parcourus deux fois, en rouge](41914-figure-2.svg)

**Conclusion.** La plus courte distance est $28b$.

## Going further

Si la machine peut finir son travail ailleurs qu'en $A$, peut-elle faire un trajet plus court que $28b$ ? (Regarde ce que devient le décompte des carrefours impairs quand le départ et l'arrivée sont différents.)
