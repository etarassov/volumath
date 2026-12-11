---
id: "42214"
title: "Une route fermée pour travaux : toujours au plus trois routes"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, graphe-oriente, chemins, demonstration, plus-court-chemin]
adapted_from: null
see_also: ["42213"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30831 ; книга Автор Генкин С.А., Итенберг И.В., Фомин Д.В. Год издания 1994 Название Ленинградские математические кружки глава Номер 13 Название Графы-2 задача Номер 053 ; hypothèse « au plus une route entre deux villes » ajoutée à l'énoncé, nécessaire à la preuve ; la solution de la source est incomplète pour le trajet de A à D, refaite ici"
  url: "https://problems.ru/view_problem_details_new.php?id=30831"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30831.html"
---
## Statement

Au pays d'Orientation, toutes les routes sont à sens unique, deux villes sont reliées par au plus une route, et, de n'importe quelle ville, on peut aller à n'importe quelle autre en passant par au plus **deux** routes.

On ferme une route pour travaux, mais de telle sorte que, de chaque ville, on puisse encore aller à chaque autre ville.

Montrer que, pour chaque couple de villes, on peut le faire en passant par au plus **trois** routes.

## Hints

1. Appelle $A \to B$ la route fermée. Pour quels couples de villes un trajet de deux routes passait-il par $A \to B$ ? Il faut que $A \to B$ soit la première ou la seconde route de ce trajet.
2. Pour tout couple de villes $(C, D)$ avec $C \ne A$ et $D \ne B$, rien n'a changé.
3. Reste à traiter les trajets de $C$ à $B$ et de $A$ à $D$. Pour aller à $B$, considère la ville $E$ située juste avant $B$ sur un trajet de $A$ à $B$ qui existe encore.

## Solution

Notons $A \to B$ la route fermée. Un trajet d'au plus deux routes qui utilise $A \to B$ doit la prendre comme première route (donc il part de $A$) ou comme seconde route (donc il arrive en $B$) ; ou bien c'est cette seule route $A \to B$. Pour un couple $(C, D)$ avec $C \ne A$ et $D \ne B$, les trajets d'au plus deux routes existent donc toujours, la fermeture ne change rien.

Il reste trois sortes de couples : $(C, B)$, $(A, D)$ et $(A, B)$.

**Deux villes utiles.** Après la fermeture, on peut encore aller de $A$ à $B$ : prenons un tel trajet. Soit $F$ la ville qui suit $A$ et $E$ la ville qui précède $B$ sur ce trajet. On a $F \ne B$ (il n'y a pas de seconde route de $A$ vers $B$) et $E \ne A$ (pour la même raison).

**Aller de $C$ à $B$, avec $C \ne A$.** Entre $C$ et $E$, il y avait un trajet d'au plus deux routes, qui ne passe pas par $A \to B$ (car $C \ne A$ et $E \ne B$). Puis on prend la route $E \to B$. Total : au plus trois routes. (Si $C = E$, une seule route suffit.)

**Aller de $A$ à $D$, avec $D \ne B$.** Depuis $F$, il y avait un trajet d'au plus deux routes vers $D$, qui ne passe pas par $A \to B$ ($F \ne A$ et $D \ne B$). On prend la route $A \to F$ puis ce trajet : au plus trois routes.

**Aller de $A$ à $B$.** Entre $A$ et $E$, il y avait un trajet d'au plus deux routes. Il ne peut pas être $A \to B \to E$ : cela demanderait une route de $B$ vers $E$ en plus de la route $E \to B$, alors que deux villes sont reliées par au plus une route. Il ne passe donc pas par la route fermée, et reste valable. On y ajoute la route $E \to B$ : au plus trois routes.

**Conclusion.** Après la fermeture, de toute ville on va à toute autre en au plus trois routes.
