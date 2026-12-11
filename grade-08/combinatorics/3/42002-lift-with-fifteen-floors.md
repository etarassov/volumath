---
id: "42002"
title: "L'ascenseur à deux boutons dans un immeuble de quinze étages"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [graphe, connexite, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["42001"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31355 ; Иванов С.В., «Математический кружок», гл. 14 «Разные задачи», № 11"
  url: "https://problems.ru/view_problem_details_new.php?id=31355"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31355.html"
---

## Statement

Dans un immeuble de $15$ étages, numérotés de $1$ à $15$, l'ascenseur n'a que deux boutons : « $+7$ » (monter de $7$ étages) et « $-9$ » (descendre de $9$ étages). On n'a le droit d'appuyer sur un bouton que si l'étage d'arrivée existe.

Peut-on aller du $3^{\text{e}}$ étage au $12^{\text{e}}$ ?

## Hints

1. Depuis le $3^{\text{e}}$ étage, quels boutons peut-on utiliser ? Écrivez où l'on peut aller, puis recommencez depuis l'étage obtenu.
2. Dans un immeuble aussi petit, depuis chaque étage il y a presque toujours un seul bouton possible : le trajet est imposé.
3. On peut aussi raisonner à l'envers : par quel étage doit-on passer juste avant le $12^{\text{e}}$ ?

## Solution

**Réponse : non.**

*Première méthode : suivre le trajet.* Depuis un étage $f$, le bouton « $+7$ » n'est possible que si $f \le 8$, le bouton « $-9$ » seulement si $f \ge 10$. Depuis chaque étage, il n'y a donc **au plus un** bouton utilisable (et aucun depuis le $9^{\text{e}}$). Le trajet est imposé. En partant du $3^{\text{e}}$ :
$$3 \to 10 \to 1 \to 8 \to 15 \to 6 \to 13 \to 4 \to 11 \to 2 \to 9 .$$
Du $9^{\text{e}}$ étage on ne peut plus aller nulle part ($9 + 7 = 16$ n'existe pas, $9 - 9 = 0$ non plus). Le $12^{\text{e}}$ étage n'a jamais été atteint : c'est impossible.

*Seconde méthode : remonter à rebours.* On n'arrive au $12^{\text{e}}$ qu'en venant du $5^{\text{e}}$ (par « $+7$ »), car venir du $21^{\text{e}}$ (par « $-9$ ») est impossible. On n'arrive au $5^{\text{e}}$ qu'en venant du $14^{\text{e}}$, et au $14^{\text{e}}$ qu'en venant du $7^{\text{e}}$. Enfin, on n'arrive jamais au $7^{\text{e}}$ : il faudrait venir du $0^{\text{e}}$ ou du $16^{\text{e}}$. Donc le $12^{\text{e}}$ est hors de portée depuis n'importe quel étage de départ autre que ceux de cette chaîne $7 \to 14 \to 5 \to 12$, et le $3^{\text{e}}$ n'en fait pas partie.
