---
id: "41168"
title: "Un cercle tangent et une corde parallèle"
grade: 10
theme: geometry
difficulty: 3
duration_min: 20
tags: [tangente, angle-inscrit, bissectrice, corde, paralleles, angle-tangentiel]
adapted_from: null
see_also: ["41162", "7225"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Маги и Джинны», листок «Углы в окружности» (К. Т. Гадахабадзе)"
  reference: "mathcool-2026-08-10-ugly-v-okruzhnosti.pdf, задача 8"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-10-ugly-v-okruzhnosti.pdf"
---

## Statement

Un cercle passe par le sommet $B$ du triangle $ABC$, est tangent au côté $[AC]$ en $E$, et recoupe les côtés $[AB]$ et $[BC]$ en $M$ et $K$. On constate que le segment $[MK]$ est parallèle à $(AC)$.

Démontrer que $[BE]$ est la bissectrice de l'angle $\widehat{ABC}$.

## Hints

1. Il suffit de montrer que les cordes $[EM]$ et $[EK]$ sont égales : elles sous-tendent alors des angles inscrits égaux en $B$.
2. Soit $O$ le centre du cercle. La tangente en $E$ est perpendiculaire au rayon $[OE]$. Et la corde $[MK]$ ?
3. La droite qui passe par le centre et qui est perpendiculaire à une corde est sa médiatrice.

## Solution

Soit $O$ le centre du cercle.

**$E$ est sur la médiatrice de $[MK]$.** La droite $(AC)$ est tangente au cercle en $E$, donc elle est perpendiculaire au rayon $(OE)$. Comme $(MK)$ est parallèle à $(AC)$, la droite $(OE)$ est aussi perpendiculaire à $(MK)$. Or la perpendiculaire à une corde passant par le centre du cercle est la médiatrice de cette corde. Donc $(OE)$ est la médiatrice de $[MK]$, et $E$ est à égale distance de $M$ et de $K$ : $EM = EK$.

**Conclusion.** Les cordes égales $[EM]$ et $[EK]$ sous-tendent des arcs égaux, $EM$ et $EK$, qui ne contiennent pas $B$. Les angles inscrits qui s'appuient dessus sont égaux :

$$\widehat{MBE} = \widehat{EBK}, \quad \text{c'est-à-dire} \quad \widehat{ABE} = \widehat{EBC}.$$

Donc $[BE]$ est la bissectrice de l'angle $\widehat{ABC}$.

**Avec l'angle entre la tangente et la corde.** Cet angle est égal à l'angle inscrit qui s'appuie sur l'arc compris entre elles. Ainsi $\widehat{AEM} = \widehat{EBM}$. Les droites $(MK)$ et $(AC)$ sont parallèles, donc les angles alternes-internes $\widehat{AEM}$ et $\widehat{EMK}$ sont égaux. Enfin $\widehat{EMK} = \widehat{EBK}$, car ils s'appuient tous deux sur l'arc $EK$. En enchaînant : $\widehat{EBM} = \widehat{EBK}$.
