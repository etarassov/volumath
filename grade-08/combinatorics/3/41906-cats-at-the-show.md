---
id: "41906"
title: "Chats et chattes à l'exposition"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [double-comptage, graphe, raisonnement-par-l-absurde, denombrement]
adapted_from: null
see_also: ["41905"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 88269 ; книга Козлова Е.Г. «Сказки и подсказки», задача 337"
  url: "https://problems.ru/view_problem_details_new.php?id=88269"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/88269.html"
---

## Statement

À une exposition féline, $10$ chats (mâles) et $19$ chattes sont assis en rang, côte à côte. À côté de chaque chatte est assis (au moins) un chat plus gros qu'elle.

Montrer qu'à côté de chaque chat est assise (au moins) une chatte plus mince que lui.

## Hints

1. Pour chaque chatte, tu peux choisir un chat voisin plus gros qu'elle. Représente ce choix par une flèche qui va du chat vers la chatte. Combien de flèches obtiens-tu ?
2. Combien de flèches peuvent partir d'un même chat ? Pense à ses voisins.
3. Raisonne par l'absurde : suppose qu'un chat n'ait aucune chatte plus mince à côté de lui. Combien de flèches partent de lui ?

## Solution

Pour chaque chatte, choisissons un voisin qui est un chat plus gros qu'elle (il en existe un, par hypothèse) et traçons une flèche de ce chat vers la chatte. On obtient $19$ flèches : une par chatte.

Une flèche va toujours d'un chat vers une chatte voisine **plus mince** que lui. Un chat a au plus deux voisins, donc **au plus deux flèches** partent de chaque chat.

Supposons qu'il existe un chat $C$ qui n'a à côté de lui aucune chatte plus mince que lui. Alors aucune flèche ne part de $C$. Il reste $9$ chats, qui envoient chacun au plus $2$ flèches, soit au plus $9 \times 2 = 18$ flèches au total. Mais il y a $19$ flèches : c'est une contradiction.

**Conclusion.** Il n'existe pas un tel chat : à côté de chaque chat est assise une chatte plus mince que lui.

## Going further

Que se passe-t-il s'il y a $10$ chats et seulement $17$ chattes ? Le raisonnement fonctionne-t-il encore ?
