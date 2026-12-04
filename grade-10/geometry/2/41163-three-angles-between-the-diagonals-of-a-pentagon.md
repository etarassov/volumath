---
id: "41163"
title: "Trois angles entre les diagonales d'un pentagone"
grade: 10
theme: geometry
difficulty: 2
duration_min: 15
tags: [angle-inscrit, pentagone, cercle]
adapted_from: null
see_also: ["41161", "41165"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Маги и Джинны», листок «Углы в окружности» (К. Т. Гадахабадзе)"
  reference: "mathcool-2026-08-10-ugly-v-okruzhnosti.pdf, задача 3"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-10-ugly-v-okruzhnosti.pdf"
---

## Statement

![Un pentagone ABCDE inscrit dans un cercle, avec ses cinq diagonales ; l'angle alpha est en A entre (AC) et (AD), l'angle beta en B entre (BD) et (BE), l'angle gamma en C entre (CA) et (CE)](41163-figure-1.svg)

Un pentagone $ABCDE$ est inscrit dans un cercle. On a tracé ses diagonales et marqué trois angles entre elles :

- $\alpha = \widehat{CAD}$, au sommet $A$ ;
- $\beta = \widehat{DBE}$, au sommet $B$ ;
- $\gamma = \widehat{ACE}$, au sommet $C$.

Quel angle du pentagone est égal à la somme $\alpha + \beta + \gamma$ ?

## Hints

1. Sur quel arc s'appuie chacun des trois angles ?
2. Un angle inscrit peut être « déplacé » : tous les angles inscrits qui s'appuient sur le même arc sont égaux. Essaie de déplacer $\alpha$ et $\gamma$ jusqu'au sommet $B$.
3. Au sommet $B$, les trois angles $\widehat{ABE}$, $\widehat{EBD}$ et $\widehat{DBC}$ sont côte à côte.

## Solution

**Réponse : l'angle $\widehat{ABC}$ du pentagone.**

On ramène les trois angles au sommet $B$, à l'aide des angles inscrits qui s'appuient sur le même arc.

- $\alpha = \widehat{CAD}$ s'appuie sur l'arc $CD$, comme $\widehat{CBD}$. Donc $\widehat{DBC} = \alpha$.
- $\gamma = \widehat{ACE}$ s'appuie sur l'arc $AE$ qui ne contient pas $C$, comme $\widehat{ABE}$. Donc $\widehat{ABE} = \gamma$.
- $\beta = \widehat{DBE}$ est déjà au sommet $B$.

Les demi-droites $[BA)$, $[BE)$, $[BD)$, $[BC)$ se suivent dans cet ordre autour de $B$, donc

$$\widehat{ABC} = \widehat{ABE} + \widehat{EBD} + \widehat{DBC} = \gamma + \beta + \alpha.$$

Avec les arcs : $\alpha + \beta + \gamma$ est la moitié de la somme des arcs $CD$, $DE$ et $EA$, c'est-à-dire la moitié de l'arc $CDEA$, qui est exactement l'arc sur lequel s'appuie $\widehat{ABC}$.
