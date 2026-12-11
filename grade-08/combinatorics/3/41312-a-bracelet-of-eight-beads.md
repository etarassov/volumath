---
id: "41312"
title: "Un bracelet de huit perles sans deux voisines de même couleur"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, cercle, symetrie, disjonction-de-cas]
adapted_from: null
see_also: ["41309", "41332", "41251"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 66036 ; Заочная олимпиада по теории вероятностей и статистике, 2017, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=66036"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/66036.html"
---

## Statement

On dispose d'un élastique et de huit perles de verre : quatre rouges identiques, deux bleues
identiques et deux vertes identiques. On enfile les huit perles sur l'élastique et on le noue
pour faire un bracelet.

Combien de bracelets différents peut-on faire de façon que deux perles de même couleur ne soient
**jamais voisines** ?

(Il n'y a pas de fermoir et le nœud ne se voit pas : deux bracelets sont les mêmes si l'on passe
de l'un à l'autre en le tournant ou en le retournant.)

## Hints

1. Commence par les perles rouges : elles sont quatre sur un cercle de huit perles, et deux
   rouges ne doivent pas se toucher.
2. Les quatre rouges sont forcément placées une perle sur deux. Où vont alors les bleues et les
   vertes ?
3. Les bleues et les vertes ne sont jamais voisines entre elles. Il reste à les ranger sur
   quatre places en cercle, à rotation et retournement près.

## Solution

Numérotons les places de $1$ à $8$ autour du bracelet.

Quatre perles rouges, deux à deux non voisines, sur huit places en cercle : entre deux rouges
consécutives il faut au moins une perle d'une autre couleur, ce qui fait au moins $4$ autres
perles. Comme il y en a exactement $4$, il y en a **exactement une** entre deux rouges
consécutives : les rouges occupent une place sur deux, par exemple $1, 3, 5, 7$.

Les places $2, 4, 6, 8$ reçoivent les deux bleues et les deux vertes. Ces places ne sont jamais
voisines (il y a toujours une rouge entre elles), donc la condition est déjà satisfaite quelle
que soit la façon de les placer. Il reste à voir combien de bracelets différents on obtient.

Sur ces quatre places, qui forment elles-mêmes un petit cercle $2, 4, 6, 8$, les deux bleues
sont :

- soit consécutives sur ce petit cercle, par exemple en $2$ et $4$ (et les vertes en $6$ et
  $8$) : on obtient le bracelet R B R B R V R V ;
- soit opposées, par exemple en $2$ et $6$ : on obtient R B R V R B R V.

Dans chaque cas, toutes les autres positions se ramènent à celle-ci en tournant le bracelet, et
les deux bracelets sont bien différents : dans le premier, les deux bleues sont séparées par une
seule perle rouge, dans le second, jamais.

**On peut faire exactement $2$ bracelets.**
