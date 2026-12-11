---
id: "42001"
title: "L'ascenseur à deux boutons : « +7 » et « −9 »"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [graphe, connexite, construction]
adapted_from: null
see_also: ["42002"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31354 ; Иванов С.В., «Математический кружок», гл. 14 «Разные задачи», № 10"
  url: "https://problems.ru/view_problem_details_new.php?id=31354"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31354.html"
---

## Statement

Dans un immeuble de $100$ étages, numérotés de $1$ à $100$, l'ascenseur n'a que deux boutons : le bouton « $+7$ » fait monter l'ascenseur de $7$ étages, le bouton « $-9$ » le fait descendre de $9$ étages. On n'a le droit d'appuyer sur un bouton que si l'étage d'arrivée existe.

1. Peut-on aller du $1^{\text{er}}$ étage au $2^{\text{e}}$ ?
2. Peut-on aller du $2^{\text{e}}$ étage au $1^{\text{er}}$ ?
3. Peut-on aller de n'importe quel étage à n'importe quel autre ?

## Hints

1. Pour la question 1, on veut gagner un seul étage. Combien de fois faut-il monter de $7$ pour dépasser un multiple de $9$ de très peu ? Essayez $4$ fois « $+7$ », soit $+28$.
2. Pour la question 3, il suffit de savoir monter d'un étage et descendre d'un étage, depuis n'importe quel étage.
3. Attention à ne jamais sortir de l'immeuble : si l'on est en haut, on commence par descendre, si l'on est en bas, on commence par monter.

## Solution

**1.** Oui. On appuie quatre fois sur « $+7$ » : $1 \to 8 \to 15 \to 22 \to 29$, puis trois fois sur « $-9$ » : $29 \to 20 \to 11 \to 2$. Au total, $4 \times 7 - 3 \times 9 = 28 - 27 = 1$ étage gagné.

**2.** Oui. Cinq fois « $+7$ » : $2 \to 9 \to 16 \to 23 \to 30 \to 37$, puis quatre fois « $-9$ » : $37 \to 28 \to 19 \to 10 \to 1$. On a fait $5 \times 7 - 4 \times 9 = 35 - 36 = -1$.

**3.** Oui. Il suffit de montrer que, depuis n'importe quel étage, on peut monter d'**un** étage (s'il existe) et descendre d'**un** étage (s'il existe) : en répétant, on va alors n'importe où.

*Monter d'un étage depuis l'étage $f \le 99$.* On utilise la méthode de la question 1 : quatre fois « $+7$ » et trois fois « $-9$ ». Si $f \le 50$, on commence par les quatre « $+7$ » : on ne dépasse jamais $f + 28 \le 78$. Si $f > 50$, on commence par les trois « $-9$ » : on descend au plus à $f - 27 > 23$, puis on remonte par pas de $7$ sans jamais dépasser $f + 1 \le 100$.

*Descendre d'un étage depuis l'étage $f \ge 2$.* On utilise la méthode de la question 2 : cinq fois « $+7$ » et quatre fois « $-9$ ». Si $f \le 50$, on commence par les cinq « $+7$ » : on monte au plus à $f + 35 \le 85$. Si $f > 50$, on commence par les quatre « $-9$ » : on descend à $f - 36 > 14$, puis on remonte jusqu'à $f - 1$.

On peut donc aller de n'importe quel étage à n'importe quel autre.

## Going further

On peut voir cet immeuble comme un dessin : un point par étage, et une flèche d'un étage à un autre quand un bouton permet ce trajet. La question 3 demande alors si tous les points sont « reliés » entre eux. L'exercice suivant, avec seulement $15$ étages, montre que la réponse dépend du nombre d'étages.
