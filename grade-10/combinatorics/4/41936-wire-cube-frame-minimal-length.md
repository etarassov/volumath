---
id: "41936"
title: "Le plus court fil pour une armature de cube"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, degre, parite, minimum, cube, construction]
adapted_from: null
see_also: ["2023", "41914", "42012"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73716 ; журнал «Квант», 1973, № 1, задача М181 (le fil peut y être plié n'importe où ; la version proposée ici le plie seulement aux sommets du cube, ce qui est le cœur de la preuve du corrigé)"
  url: "https://problems.ru/view_problem_details_new.php?id=73716"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/73716.html"
---

## Statement

Quelle longueur minimale doit avoir un morceau de fil de fer pour fabriquer l'armature d'un cube d'arête $10 \text{ cm}$ ?

Le fil peut passer deux fois sur une même arête, il peut être plié à angle droit ou à angle plat (demi-tour), mais on ne le coupe pas. On suppose qu'il n'est plié qu'aux **sommets** du cube. L'armature doit recouvrir les douze arêtes.

## Hints

1. Chaque arête mesure $10$ cm. Si le fil passait exactement une fois sur chaque arête, quelle serait sa longueur ? Est-ce possible ?
2. Regarde un sommet du cube. Combien d'arêtes y aboutissent ? Le fil y entre et en ressort : combien d'arêtes utilise-t-il à chaque passage ?
3. Compte, pour chaque sommet, le nombre d'arêtes « parcourues » qui y aboutissent, en comptant chaque passage du fil. Que peux-tu dire de la parité pour les sommets qui ne sont pas les extrémités du fil ?
4. Additionne ces nombres sur les huit sommets : combien de passages d'arêtes, au moins, cela fait-il ?

## Solution

**La réponse : $150$ cm.**

Le fil forme un trajet le long des arêtes du cube. Appelons **parcours** chaque fois que le fil passe sur une arête (une arête peut être parcourue deux fois). Il faut $n$ parcours pour une longueur de $10 n$ cm.

**Une borne inférieure.** Regardons un sommet du cube.

- Il est atteint par trois arêtes, qui doivent toutes être recouvertes : au moins $3$ parcours y aboutissent.
- À chaque fois que le fil traverse le sommet sans y commencer ni s'y arrêter, il entre par une arête et en sort par une autre : il utilise **deux** parcours. Pour un sommet qui n'est ni le début ni la fin du fil, le nombre de parcours qui y aboutissent est donc **pair**, donc au moins $4$.
- Le début du fil et sa fin sont les deux seuls sommets où le nombre peut être impair, donc égal à $3$.

Cas où le début et la fin sont deux sommets différents : le nombre total de « bouts de parcours » aux huit sommets est au moins $6 \times 4 + 2 \times 3 = 30$. Cas où le début et la fin sont le même sommet : ce sommet a lui aussi un nombre pair de parcours, donc au moins $4$, et le total est au moins $8 \times 4 = 32$. Dans tous les cas, ce total est au moins $30$. Or chaque parcours a **deux** bouts : le nombre de parcours est au moins $30 \div 2 = 15$, et le fil mesure au moins $150$ cm.

**Un fil de $150$ cm.** Nommons les sommets $A, B, C, D$ (face du bas) et $E, F, G, H$ (face du haut, $E$ au-dessus de $A$, $F$ au-dessus de $B$, etc.). Parcourons deux fois les arêtes $AB$, $CD$ et $EH$ et une fois chacune des neuf autres arêtes, de façon à former le trajet
$$F \to B \to A \to E \to H \to D \to C \to D \to A \to B \to C \to G \to H \to E \to F \to G.$$
Il a $15$ parcours : $FB$, $BA$, $AE$, $EH$, $HD$, $DC$, $CD$, $DA$, $AB$, $BC$, $CG$, $GH$, $HE$, $EF$, $FG$. Chaque arête du cube y figure, et $AB$, $CD$, $EH$ deux fois : $9 + 3 \times 2 = 15$. Le fil mesure $150$ cm.

**Conclusion.** La longueur minimale est $150$ cm.

## Going further

Que devient la longueur minimale si les deux extrémités du fil doivent se rejoindre pour former une boucle fermée ? Montre qu'elle est de $160$ cm.
